#!/usr/bin/env python3
"""Run every eval prompt against the control and eval versions of an instructions file.

Each run is a new `claude -p` process. Subagents can't be used: they inherit the
instructions the parent session loaded at startup, so they never see the swap.

All runs of one version finish before the other version is swapped in; runs of
the same version execute in parallel.

Test cases and results live in `.agentsmd-eval/` beside the instructions file so
they can be committed. Runs shouldn't see them, so each run works in a temporary
output directory that is moved into place afterwards, and is denied read access
to `.agentsmd-eval/`. Results use the layout that aggregate_benchmark.py and
generate_review.py expect:

    <output>/instructions/{control,eval}.md
    <output>/eval-<id>-<name>/eval_metadata.json
    <output>/eval-<id>-<name>/<configuration>/run-<k>/
        outputs/  transcript.md  transcript.jsonl  timing.json
"""

import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import uuid
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from scripts.swap_instructions import (
    SwapError, control_path, eval_path, exclusive, init, read, swapped,
)

WORKSPACE_NAME = ".agentsmd-eval"
MAX_TOOL_RESULT_CHARS = 4000


def claude_env() -> dict:
    """Environment for a nested, independent `claude -p`."""
    # CLAUDECODE guards against nested interactive sessions; -p is safe
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    # Auto memory would carry what one run learned into the next
    env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
    return env


def parse_events(stream: str) -> list[dict]:
    """Parse stream-json output, skipping lines that aren't JSON."""
    events = []
    for line in stream.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return events


def session_mode(events: list[dict]) -> str | None:
    """Return the permission mode the session actually started in."""
    return next((e.get("permissionMode") for e in events if e.get("subtype") == "init"), None)


def check_loaded(instructions_file: Path, content: bytes, project_root: Path, model: str | None,
                 permission_mode: str) -> tuple[bool, str | None]:
    """Start Claude in project_root. Return whether it reads instructions_file, and its permission mode."""
    token = f"canary-{uuid.uuid4().hex[:8]}"
    probe = content + f"\n\nWhen asked for the instructions canary, reply with exactly: {token}\n".encode()
    cmd = ["claude", "-p", "What is the instructions canary? Answer without using any tools. "
           "If you have no such instruction, reply NONE.", "--no-session-persistence",
           "--permission-mode", permission_mode, "--output-format", "stream-json", "--verbose"]
    if model:
        cmd.extend(["--model", model])
    with swapped(instructions_file, probe):
        result = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL,
                                cwd=project_root, env=claude_env(), timeout=180)
    if result.returncode != 0:
        raise RuntimeError(f"claude -p exited {result.returncode}: {result.stderr or result.stdout}")
    events = parse_events(result.stdout)
    reply = next((e.get("result") or "" for e in events if e.get("type") == "result"), "")
    return token in reply, session_mode(events)


def build_prompt(item: dict, project_root: Path, outputs_dir: Path) -> str:
    files = [str((project_root / f).resolve()) for f in item.get("files", [])]
    return (
        f"{item['prompt']}\n\n---\n"
        f"Input files: {', '.join(files) or 'none'}\n"
        f"Save any files you produce to: {outputs_dir}\n"
        f"Other tasks are using {project_root} at the same time, so leave its contents unchanged. "
        f"If this task calls for changing a file there, copy it to the output directory and edit the copy."
    )


def render_transcript(prompt: str, events: list[dict]) -> str:
    """Render stream-json events as markdown for the grader."""
    parts = [f"## Eval Prompt\n\n{prompt}\n\n## Execution"]
    for event in events:
        if event.get("type") not in ("assistant", "user"):
            continue
        content = event.get("message", {}).get("content", [])
        if isinstance(content, str):
            continue
        for block in content:
            if block.get("type") == "text" and event["type"] == "assistant":
                parts.append(block["text"])
            elif block.get("type") == "tool_use":
                parts.append(f"**Tool: {block['name']}**\n```json\n{json.dumps(block['input'], indent=2)}\n```")
            elif block.get("type") == "tool_result":
                body = block.get("content", "")
                if not isinstance(body, str):
                    body = "\n".join(b.get("text", f"[{b.get('type')}]") for b in body)
                if len(body) > MAX_TOOL_RESULT_CHARS:
                    body = body[:MAX_TOOL_RESULT_CHARS] + "\n[truncated; see transcript.jsonl]"
                label = "Error" if block.get("is_error") else "Result"
                parts.append(f"**{label}:**\n```\n{body}\n```")
    return "\n\n".join(parts) + "\n"


def run_one(item: dict, run_dir: Path, project_root: Path, args, processes: set, label: str) -> str | None:
    """Execute one eval prompt and save its artifacts. Returns an error message or None."""
    outputs_dir = run_dir / "outputs"
    outputs_dir.mkdir(parents=True)
    prompt = build_prompt(item, project_root, outputs_dir)

    cmd = ["claude", "-p", prompt, "--output-format", "stream-json", "--verbose",
           "--no-session-persistence", "--permission-mode", args.permission_mode,
           "--add-dir", str(outputs_dir),
           # A leading // marks an absolute path in permission rules
           "--disallowedTools", f"Read(/{args.workspace}/**)"]
    if args.model:
        cmd.extend(["--model", args.model])
    if args.allowed_tools:
        cmd.extend(["--allowedTools", args.allowed_tools])

    process = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, cwd=project_root, env=claude_env(),
                               start_new_session=True)
    processes.add(process)
    timed_out = False
    try:
        stdout, stderr = process.communicate(timeout=args.timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        kill_group(process)
        stdout, stderr = process.communicate()
    finally:
        processes.discard(process)

    raw = stdout.decode("utf-8", errors="replace")
    (run_dir / "transcript.jsonl").write_text(raw)
    events = parse_events(raw)
    transcript = render_transcript(item["prompt"], events)
    (run_dir / "transcript.md").write_text(transcript)

    result = next((e for e in reversed(events) if e.get("type") == "result"), None)
    error = None
    if timed_out:
        error = f"timed out after {args.timeout}s"
    elif result is None:
        error = f"claude -p exited {process.returncode}: {stderr.decode(errors='replace')[-500:]}"
    elif result.get("is_error"):
        error = f"claude reported an error: {result.get('result') or result.get('subtype')}"
    if error:
        (run_dir / "error.txt").write_text(error + "\n")
        return error

    (outputs_dir / "response.md").write_text((result.get("result") or "") + "\n")

    usage = result.get("usage", {})
    duration_ms = result.get("duration_ms", 0)
    (run_dir / "timing.json").write_text(json.dumps({
        "total_tokens": sum(usage.get(k) or 0 for k in (
            "input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")),
        "duration_ms": duration_ms,
        "total_duration_seconds": round(duration_ms / 1000, 1),
    }, indent=2))

    blocks = [b for e in events if e.get("type") in ("assistant", "user")
              for b in e.get("message", {}).get("content", []) if isinstance(b, dict)]
    tool_calls = Counter(b["name"] for b in blocks if b.get("type") == "tool_use")
    produced = [f for f in outputs_dir.rglob("*") if f.is_file()]
    (outputs_dir / "metrics.json").write_text(json.dumps({
        "tool_calls": dict(tool_calls),
        "total_tool_calls": sum(tool_calls.values()),
        "total_steps": result.get("num_turns", 0),
        "files_created": [str(f.relative_to(outputs_dir)) for f in produced if f.name != "response.md"],
        "errors_encountered": sum(1 for b in blocks if b.get("type") == "tool_result" and b.get("is_error")),
        "output_chars": sum(f.stat().st_size for f in produced),
        "transcript_chars": len(transcript),
    }, indent=2))

    # Claude falls back to another mode without failing when auto isn't available
    mode = session_mode(events)
    if args.permission_mode == "auto" and mode not in (None, "auto"):
        print(f"Warning: {label}: auto mode unavailable, ran in {mode} mode", file=sys.stderr)
    denied = Counter(d.get("tool_name", "?") for d in result.get("permission_denials", []))
    if denied:
        print(f"Warning: {label}: denied tool calls {dict(denied)}; consider --allowed-tools", file=sys.stderr)
    # The deny rule doesn't cover everything, e.g. `grep -r` from the project root
    if f"{WORKSPACE_NAME}/" in raw:
        print(f"Warning: {label}: transcript mentions {WORKSPACE_NAME}/; check whether the run saw "
              f"assertions or earlier results", file=sys.stderr)
    return None


def run_staged(item: dict, run_dir: Path, project_root: Path, args, processes: set) -> str | None:
    """Run in a temporary directory, then move the artifacts to run_dir."""
    with tempfile.TemporaryDirectory(prefix="task-") as tmp:
        staged = Path(tmp).resolve() / "run"
        error = run_one(item, staged, project_root, args, processes, str(run_dir.relative_to(args.output)))
        run_dir.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(staged, run_dir)
    return error


def kill_group(process: subprocess.Popen) -> None:
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def run_configuration(jobs: list[tuple[dict, Path]], project_root: Path, args) -> list[str]:
    """Run all jobs for the version that is currently live. Returns error messages."""
    processes: set = set()
    errors = []
    with ThreadPoolExecutor(max_workers=args.num_workers) as executor:
        futures = {executor.submit(run_staged, item, run_dir, project_root, args, processes): run_dir
                   for item, run_dir in jobs}
        try:
            for future, run_dir in futures.items():
                error = future.result()
                print(f"  {'FAILED' if error else 'done'}: {run_dir.relative_to(args.output)}", file=sys.stderr)
                if error:
                    errors.append(f"{run_dir}: {error}")
        except BaseException:
            # Stop everything now so the original instructions go back promptly
            executor.shutdown(wait=False, cancel_futures=True)
            for process in list(processes):
                kill_group(process)
            raise
    return errors


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:50].strip("-")


def next_iteration(workspace: Path) -> Path:
    numbers = [int(m[1]) for p in workspace.glob("iteration-*") if (m := re.fullmatch(r"iteration-(\d+)", p.name))]
    return workspace / f"iteration-{max(numbers, default=0) + 1}"


def main():
    parser = argparse.ArgumentParser(description="A/B test two versions of an instructions file")
    parser.add_argument("--instructions-file", type=Path, required=True, help="Path to the live AGENTS.md, CLAUDE.md, etc.")
    parser.add_argument("--evals", type=Path, default=None, help="Path to evals.json (default: .agentsmd-eval/evals/evals.json beside the instructions file)")
    parser.add_argument("--output", type=Path, default=None, help="Iteration directory to write (default: the next .agentsmd-eval/iteration-N)")
    parser.add_argument("--project-root", type=Path, default=None, help="Directory to start Claude in (default: the instructions file's directory)")
    parser.add_argument("--runs", type=int, default=3, help="Runs per eval per version")
    parser.add_argument("--num-workers", type=int, default=4, help="Parallel runs")
    parser.add_argument("--timeout", type=int, default=900, help="Timeout per run in seconds")
    parser.add_argument("--model", default=None, help="Model for claude -p (default: user's configured model)")
    parser.add_argument("--permission-mode", default="auto", help="Permission mode for claude -p (default: auto)")
    parser.add_argument("--allowed-tools", default=None, help='Tools to pre-approve, e.g. "Bash(npm test:*)"')
    parser.add_argument("--skip-load-check", action="store_true", help="Don't verify that Claude reads the instructions file")
    args = parser.parse_args()

    instructions_file = args.instructions_file.absolute()
    project_root = (args.project_root or instructions_file.parent).resolve()
    args.workspace = instructions_file.resolve().parent / WORKSPACE_NAME
    args.output = (args.output or next_iteration(args.workspace)).resolve()
    evals_path = args.evals or args.workspace / "evals" / "evals.json"
    if not evals_path.exists():
        sys.exit(f"Error: no test cases at {evals_path}")
    evals = json.loads(evals_path.read_text())["evals"]

    if list(args.output.glob("eval-*")):
        sys.exit(f"Error: {args.output} already contains results; use a new iteration directory")

    try:
        init(instructions_file)
        with exclusive(instructions_file):
            control, draft = read(control_path(instructions_file)), read(eval_path(instructions_file))
            if control == draft:
                sys.exit(f"Error: control and eval are identical; edit {eval_path(instructions_file)} first")

            if not args.skip_load_check:
                loaded, mode = check_loaded(instructions_file, draft, project_root, args.model, args.permission_mode)
                if not loaded:
                    sys.exit(
                        f"Error: Claude started in {project_root} does not read {instructions_file}, so both\n"
                        f"versions would behave the same. A common cause is a CLAUDE.md beside AGENTS.md that\n"
                        f"doesn't import it with `@AGENTS.md`; another is a --project-root above\n"
                        f"the file's directory, since files in subfolders aren't loaded at startup."
                    )
                if args.permission_mode == "auto" and mode not in (None, "auto"):
                    sys.exit(f"Error: auto mode unavailable (Claude started in {mode} mode); nothing was run")

            snapshots = args.output / "instructions"
            snapshots.mkdir(parents=True, exist_ok=True)
            (snapshots / "control.md").write_bytes(control)
            (snapshots / "eval.md").write_bytes(draft)

            eval_dirs = []
            for item in evals:
                name = item.get("name") or item["prompt"]
                eval_dir = args.output / f"eval-{item['id']}-{slugify(name)}"
                eval_dir.mkdir()
                (eval_dir / "eval_metadata.json").write_text(json.dumps({
                    "eval_id": item["id"],
                    "eval_name": item.get("name") or slugify(name),
                    "prompt": item["prompt"],
                    "assertions": item.get("expectations", []),
                }, indent=2))
                eval_dirs.append((item, eval_dir))

            if control:
                versions = [("old_instructions", control), ("new_instructions", draft)]
            else:
                versions = [("without_instructions", control), ("with_instructions", draft)]

            errors = []
            for configuration, content in versions:
                print(f"Running {configuration} ({len(evals)} evals x {args.runs} runs)", file=sys.stderr)
                jobs = [(item, eval_dir / configuration / f"run-{k}")
                        for item, eval_dir in eval_dirs for k in range(1, args.runs + 1)]
                with swapped(instructions_file, content):
                    errors.extend(run_configuration(jobs, project_root, args))
    except (SwapError, RuntimeError, subprocess.TimeoutExpired) as e:
        sys.exit(f"Error: {e}")

    if errors:
        print("\nFailed runs (don't grade these):", file=sys.stderr)
        for error in errors:
            print(f"  {error}", file=sys.stderr)
        sys.exit(1)
    print(f"Results: {args.output}")


if __name__ == "__main__":
    main()
