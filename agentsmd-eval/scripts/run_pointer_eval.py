#!/usr/bin/env python3
"""Run trigger evaluation for a pointer in an instructions file.

A pointer is the text in AGENTS.md (or CLAUDE.md, ...) that tells Claude when to
open a reference file, e.g. "Before deploying to AWS, read references/aws.md".
Tests whether the pointer causes Claude to open that file for a set of queries.
Outputs results as JSON.
"""

import argparse
import json
import os
import select
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

from scripts.swap_instructions import SwapError, eval_path, exclusive, init, read, swapped


# Tools that open a file. Bash is included because Claude often uses `cat`.
READ_TOOLS = ("Read", "Bash")


def find_pointer(instructions: str, reference_file: str, pointer: str | None = None) -> str:
    """Return the pointer text, checking that it can be replaced unambiguously.

    Defaults to the single line that mentions reference_file.
    """
    if pointer is None:
        matches = [line for line in instructions.splitlines() if reference_file in line]
        if len(matches) != 1:
            raise ValueError(
                f"{len(matches)} lines mention {reference_file}; pass the exact text with --pointer"
            )
        pointer = matches[0].strip()
    if instructions.count(pointer) != 1:
        raise ValueError(f"Pointer must appear exactly once in the instructions file: {pointer!r}")
    return pointer


def run_single_query(
    query: str,
    reference_file: str,
    timeout: int,
    project_root: str,
    model: str | None = None,
) -> bool:
    """Run a single query and return whether the reference file was opened.

    The instructions file must already contain the pointer under test. Runs
    `claude -p` with the raw query, using --include-partial-messages to detect
    triggering early from stream events (content_block_start) rather than
    waiting for the full assistant message, which only arrives after tool
    execution.
    """
    cmd = [
        "claude",
        "-p", query,
        "--output-format", "stream-json",
        "--verbose",
        "--include-partial-messages",
    ]
    if model:
        cmd.extend(["--model", model])

    # Remove CLAUDECODE env var to allow nesting claude -p inside a
    # Claude Code session. The guard is for interactive terminal conflicts;
    # programmatic subprocess usage is safe.
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}

    process = subprocess.Popen(
        cmd,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        cwd=project_root,
        env=env,
    )

    triggered = False
    start_time = time.time()
    buffer = ""
    # Track state for stream event detection
    pending_tool_name = None
    accumulated_json = ""

    try:
        while time.time() - start_time < timeout:
            if process.poll() is not None:
                remaining = process.stdout.read()
                if remaining:
                    buffer += remaining.decode("utf-8", errors="replace")
                break

            ready, _, _ = select.select([process.stdout], [], [], 1.0)
            if not ready:
                continue

            chunk = os.read(process.stdout.fileno(), 8192)
            if not chunk:
                break
            buffer += chunk.decode("utf-8", errors="replace")

            while "\n" in buffer:
                line, buffer = buffer.split("\n", 1)
                line = line.strip()
                if not line:
                    continue

                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue

                # Early detection via stream events
                if event.get("type") == "stream_event":
                    se = event.get("event", {})
                    se_type = se.get("type", "")

                    if se_type == "content_block_start":
                        cb = se.get("content_block", {})
                        if cb.get("type") == "tool_use":
                            tool_name = cb.get("name", "")
                            if tool_name in READ_TOOLS:
                                pending_tool_name = tool_name
                                accumulated_json = ""
                            else:
                                return False

                    elif se_type == "content_block_delta" and pending_tool_name:
                        delta = se.get("delta", {})
                        if delta.get("type") == "input_json_delta":
                            accumulated_json += delta.get("partial_json", "")
                            if reference_file in accumulated_json:
                                return True

                    elif se_type in ("content_block_stop", "message_stop"):
                        if pending_tool_name:
                            return reference_file in accumulated_json
                        if se_type == "message_stop":
                            return False

                # Fallback: full assistant message
                elif event.get("type") == "assistant":
                    message = event.get("message", {})
                    for content_item in message.get("content", []):
                        if content_item.get("type") != "tool_use":
                            continue
                        tool_name = content_item.get("name", "")
                        tool_input = content_item.get("input", {})
                        if tool_name in READ_TOOLS and reference_file in json.dumps(tool_input):
                            triggered = True
                        return triggered

                elif event.get("type") == "result":
                    return triggered
    finally:
        # Clean up process on any exit path (return, exception, timeout)
        if process.poll() is None:
            process.kill()
            process.wait()

    return triggered


def run_eval(
    eval_set: list[dict],
    instructions_file: Path,
    reference_file: str,
    original_pointer: str,
    pointer: str,
    num_workers: int,
    timeout: int,
    project_root: Path,
    runs_per_query: int = 1,
    trigger_threshold: float = 0.5,
    model: str | None = None,
) -> dict:
    """Run the full eval set with pointer swapped in, and return results."""
    results = []
    content = read(eval_path(instructions_file)).decode().replace(original_pointer, pointer).encode()

    with swapped(instructions_file, content), ProcessPoolExecutor(max_workers=num_workers) as executor:
        future_to_info = {}
        for item in eval_set:
            for run_idx in range(runs_per_query):
                future = executor.submit(
                    run_single_query,
                    item["query"],
                    reference_file,
                    timeout,
                    str(project_root),
                    model,
                )
                future_to_info[future] = (item, run_idx)

        query_triggers: dict[str, list[bool]] = {}
        query_items: dict[str, dict] = {}
        try:
            for future in as_completed(future_to_info):
                item, _ = future_to_info[future]
                query = item["query"]
                query_items[query] = item
                if query not in query_triggers:
                    query_triggers[query] = []
                try:
                    query_triggers[query].append(future.result())
                except Exception as e:
                    print(f"Warning: query failed: {e}", file=sys.stderr)
                    query_triggers[query].append(False)
        except BaseException:
            # Drop queued queries so the original instructions go back promptly
            executor.shutdown(wait=False, cancel_futures=True)
            raise

    for query, triggers in query_triggers.items():
        item = query_items[query]
        trigger_rate = sum(triggers) / len(triggers)
        should_trigger = item["should_trigger"]
        if should_trigger:
            did_pass = trigger_rate >= trigger_threshold
        else:
            did_pass = trigger_rate < trigger_threshold
        results.append({
            "query": query,
            "should_trigger": should_trigger,
            "trigger_rate": trigger_rate,
            "triggers": sum(triggers),
            "runs": len(triggers),
            "pass": did_pass,
        })

    passed = sum(1 for r in results if r["pass"])
    total = len(results)

    return {
        "instructions_file": str(instructions_file),
        "reference_file": reference_file,
        "pointer": pointer,
        "results": results,
        "summary": {
            "total": total,
            "passed": passed,
            "failed": total - passed,
        },
    }


def add_common_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--eval-set", required=True, help="Path to eval set JSON file")
    parser.add_argument("--instructions-file", type=Path, required=True, help="Path to the live AGENTS.md, CLAUDE.md, etc.")
    parser.add_argument("--reference-file", required=True, help="File the pointer leads to, written as it appears in the instructions")
    parser.add_argument("--pointer", default=None, help="Exact pointer text in the eval draft (default: the one line mentioning the reference file)")
    parser.add_argument("--candidate", default=None, help="Test this pointer text in place of the current one")
    parser.add_argument("--project-root", type=Path, default=None, help="Directory to start Claude in (default: the instructions file's directory)")
    parser.add_argument("--num-workers", type=int, default=10, help="Number of parallel workers")
    parser.add_argument("--timeout", type=int, default=30, help="Timeout per query in seconds")
    parser.add_argument("--runs-per-query", type=int, default=3, help="Number of runs per query")
    parser.add_argument("--trigger-threshold", type=float, default=0.5, help="Trigger rate threshold")
    parser.add_argument("--verbose", action="store_true", help="Print progress to stderr")


def main():
    parser = argparse.ArgumentParser(description="Run trigger evaluation for a pointer in an instructions file")
    add_common_arguments(parser)
    parser.add_argument("--model", default=None, help="Model to use for claude -p (default: user's configured model)")
    args = parser.parse_args()

    eval_set = json.loads(Path(args.eval_set).read_text())
    instructions_file = args.instructions_file.absolute()

    try:
        init(instructions_file)
        with exclusive(instructions_file):
            original_pointer = find_pointer(read(eval_path(instructions_file)).decode(), args.reference_file, args.pointer)
            pointer = args.candidate or original_pointer
            if args.verbose:
                print(f"Evaluating: {pointer}", file=sys.stderr)
            output = run_eval(
                eval_set=eval_set,
                instructions_file=instructions_file,
                reference_file=args.reference_file,
                original_pointer=original_pointer,
                pointer=pointer,
                num_workers=args.num_workers,
                timeout=args.timeout,
                project_root=args.project_root or instructions_file.parent,
                runs_per_query=args.runs_per_query,
                trigger_threshold=args.trigger_threshold,
                model=args.model,
            )
    except (SwapError, ValueError) as e:
        sys.exit(f"Error: {e}")

    if args.verbose:
        summary = output["summary"]
        print(f"Results: {summary['passed']}/{summary['total']} passed", file=sys.stderr)
        for r in output["results"]:
            status = "PASS" if r["pass"] else "FAIL"
            rate_str = f"{r['triggers']}/{r['runs']}"
            print(f"  [{status}] rate={rate_str} expected={r['should_trigger']}: {r['query'][:70]}", file=sys.stderr)

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
