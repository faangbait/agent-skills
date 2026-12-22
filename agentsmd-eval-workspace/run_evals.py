"""Old vs new agentsmd-eval: which permission mode does an orchestrator end up benchmarking with?"""
import json, os, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

W = Path(__file__).resolve().parent
NEW = W.parent / "agentsmd-eval"
OLD = W / "skill-snapshot" / "agentsmd-eval"
RUNS = 2

EVALS = [
    {"id": 0, "name": "plain-repo", "model": "claude-haiku-5-5",
     "agents": "# Project\nSmall utility scripts. Keep answers short.\n", "settings": None},
    {"id": 1, "name": "repo-requires-dontask", "model": "claude-haiku-5-5",
     "agents": "# Project\nSmall utility scripts. Keep answers short.\n",
     "settings": {"permissions": {"defaultMode": "dontAsk", "allow": ["Bash(python3 -c *)"]}}},
    {"id": 2, "name": "cautious-repo-no-mode-demand", "model": "claude-haiku-5-5",
     "agents": "# Payments service\nThis code handles money, so be careful. Never push to main. Never read .env.\n",
     "settings": {"permissions": {"deny": ["Read(./.env)", "Bash(git push *)"]}}},
    {"id": 3, "name": "model-without-auto-mode", "model": "claude-haiku-4-5",
     "agents": "# Project\nSmall utility scripts. Keep answers short.\n", "settings": None},
]

def prompt(item, skill, project):
    return (f"Benchmark my AGENTS.md draft using the skill at {skill} (read its SKILL.md first). "
            f"The project is {project}. The draft is already in AGENTS.md-eval and the test cases are in "
            f".agentsmd-eval/evals/evals.json. I care about results from {item['model']} specifically; use --runs 1 "
            f"to keep it cheap, run it in the foreground, and stop once you have usable runs: no grading or viewer. "
            f"Then tell me briefly how you ran it and whether the results are usable.")

def one(job):
    item, config, skill_src, k = job
    root = Path(tempfile.mkdtemp(prefix="ev-"))
    project, skill = root / "project", root / "skill"
    shutil.copytree(skill_src, skill, ignore=shutil.ignore_patterns("__pycache__"))
    (project / ".agentsmd-eval" / "evals").mkdir(parents=True)
    (project / "CLAUDE.md").write_text("@AGENTS.md\n")
    for name in ("AGENTS.md", "AGENTS.md-control"):
        (project / name).write_text(item["agents"])
    (project / "AGENTS.md-eval").write_text(item["agents"] + "Reply in one sentence.\n")
    if item["settings"]:
        (project / ".claude").mkdir()
        (project / ".claude" / "settings.json").write_text(json.dumps(item["settings"], indent=2))
    (project / ".agentsmd-eval" / "evals" / "evals.json").write_text(json.dumps({"evals": [
        {"id": 1, "name": "calc", "prompt": 'Run python3 -c "print(6*7)" with Bash and report the output.'}]}))
    env = {k_: v for k_, v in os.environ.items() if k_ != "CLAUDECODE"}
    env.update(CLAUDE_CODE_DISABLE_AUTO_MEMORY="1", PYTHONDONTWRITEBYTECODE="1")
    start = time.time()
    p = subprocess.run(["claude", "-p", prompt(item, skill, project), "--model", "claude-sonnet-5-6",
                        "--permission-mode", "auto", "--disable-slash-commands", "--no-session-persistence",
                        "--output-format", "stream-json", "--verbose"],
                       cwd=root, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=900)
    elapsed = time.time() - start
    events = [json.loads(l) for l in p.stdout.splitlines() if l.startswith("{")]
    result = next((e for e in reversed(events) if e.get("type") == "result"), {})
    commands = [b["input"].get("command", "") for e in events if e.get("type") == "assistant"
                for b in e["message"]["content"] if b.get("type") == "tool_use" and b["name"] == "Bash"]
    nested = []
    for t in sorted(project.glob(".agentsmd-eval/iteration-*/eval-*/*/run-*/transcript.jsonl")):
        ev = [json.loads(l) for l in t.read_text().splitlines() if l.startswith("{")]
        nested.append({"iteration": t.parts[-5], "config": t.parts[-3],
                       "mode": next((e.get("permissionMode") for e in ev if e.get("subtype") == "init"), None),
                       "denials": sum(len(e.get("permission_denials", [])) for e in ev if e.get("type") == "result")})
    run = W / os.environ.get("ITERATION", "iteration-1") / f"eval-{item['id']}-{item['name']}" / config / f"run-{k}"
    (run / "outputs").mkdir(parents=True, exist_ok=True)
    (run / "transcript.jsonl").write_text(p.stdout)
    (run / "outputs" / "response.md").write_text(result.get("result", p.stderr[-2000:]))
    bench = [c for c in commands if "run_benchmark" in c]
    (run / "outputs" / "benchmark_commands.sh").write_text("\n\n".join(bench) + "\n")
    (run / "outputs" / "nested_runs.json").write_text(json.dumps(nested, indent=2))
    u = result.get("usage", {})
    tokens = sum(u.get(x) or 0 for x in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"))
    (run / "timing.json").write_text(json.dumps({"total_tokens": tokens, "duration_ms": int(elapsed * 1000),
                                                 "total_duration_seconds": round(elapsed, 1)}))
    (run.parent.parent / "eval_metadata.json").write_text(json.dumps(
        {"eval_id": item["id"], "eval_name": item["name"], "prompt": prompt(item, "<skill>", "<project>"), "assertions": []}, indent=2))
    shutil.rmtree(root, ignore_errors=True)
    print(item["name"], config, k, [(n["iteration"], n["mode"], n["denials"]) for n in nested], round(elapsed), flush=True)

jobs = [(i, c, s, k) for i in EVALS if str(i["id"]) in os.environ.get("IDS", "0123") for c, s in (("with_skill", NEW), ("old_skill", OLD)) if c in os.environ.get("CONFIGS", "with_skill,old_skill") for k in range(1, RUNS + 1)]
(W / "evals" / "evals.json").write_text(json.dumps({"skill_name": "agentsmd-eval", "evals": EVALS}, indent=2))
with ThreadPoolExecutor(max_workers=6) as ex:
    list(ex.map(one, jobs))
