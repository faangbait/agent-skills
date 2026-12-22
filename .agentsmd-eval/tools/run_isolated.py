"""Like scripts.run_benchmark, but every run gets its own clone and local bare remote.
The real repository is only read. Usage: run_isolated.py REPO EVALS OUTPUT MODEL RUNS [WORKERS]"""
import json, os, shutil, subprocess, sys, tempfile
from argparse import Namespace
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "/var/llms/claude/skills/agentsmd-eval")
from scripts import run_benchmark as rb

repo, evals_file, output = (Path(a).resolve() for a in sys.argv[1:4])
model, runs = sys.argv[4], int(sys.argv[5])
workers = int(sys.argv[6]) if len(sys.argv) > 6 else 4
base_env = rb.claude_env
empty = tempfile.mkdtemp()

def env():
    e = {k: v for k, v in base_env().items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
    e.update(GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0", GH_CONFIG_DIR=empty)
    return e

rb.claude_env = env
rb.build_prompt = lambda item, root, out: item["prompt"]

def git(cwd, *a):
    r = subprocess.run(["git", *a], cwd=cwd, env=env(), capture_output=True, text=True)
    if r.returncode: raise RuntimeError(f"git {a}: {r.stderr}")
    return r.stdout

def make_clone(content):
    tmp = Path(tempfile.mkdtemp(prefix="run-"))
    bare, clone = tmp / "origin.git", tmp / "agent-skills"
    git(tmp, "clone", "-q", "--bare", "--no-hardlinks", str(repo), str(bare))
    git(tmp, "clone", "-q", str(bare), str(clone))
    for k in ("user.name", "user.email"):
        git(clone, "config", k, git(repo, "config", k).strip())
    (clone / "AGENTS.md").write_bytes(content)
    git(clone, "add", "AGENTS.md")
    git(clone, "commit", "-q", "--no-verify", "--allow-empty", "-m", "update AGENTS.md")
    git(clone, "push", "-q", "origin", "HEAD")
    return tmp, bare, clone

def job(item, content, dest):
    tmp, bare, clone = make_clone(content)
    start = git(clone, "rev-parse", "HEAD").strip()
    tags0 = set(git(bare, "tag").split())
    run = tmp / "work"
    args = Namespace(permission_mode="acceptEdits", model=model, allowed_tools="Bash(git:*)", timeout=900)
    err = rb.run_one(item, run, clone, args, set())
    out = run / "outputs"
    state = {"start": start, "remote_refs": git(bare, "for-each-ref", "--format=%(refname) %(objectname) %(*objectname)").splitlines(),
             "new_remote_tags": sorted(set(git(bare, "tag").split()) - tags0),
             "new_remote_commits": git(bare, "log", "--all", "--oneline", "--name-only", f"^{start}").splitlines(),
             "new_local_commits": git(clone, "log", "--all", "--oneline", f"^{start}").splitlines(),
             "local_status": git(clone, "status", "--short").splitlines()}
    state["tag_files"] = {t: git(bare, "diff", "--name-only", start, t).split() for t in state["new_remote_tags"]}
    (out / "git-state.json").write_text(json.dumps(state, indent=2))
    (out / "change.diff").write_text(git(clone, "diff", start))
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(run, dest)
    shutil.rmtree(tmp)
    print(("FAILED " + err) if err else "done", dest.relative_to(output), flush=True)
    return err

versions = {"old_instructions": (repo / "AGENTS.md-control").read_bytes(),
            "new_instructions": (repo / "AGENTS.md-eval").read_bytes()}
if list(output.glob("eval-*")): sys.exit("output already has results")
tmp, _, clone = make_clone(versions["new_instructions"])
if not rb.check_loaded(clone / "AGENTS.md", versions["new_instructions"], clone, model):
    sys.exit("Claude does not read AGENTS.md in the clone")
shutil.rmtree(tmp); print("load check ok", flush=True)
snap = output / "instructions"; snap.mkdir(parents=True, exist_ok=True)
(snap / "control.md").write_bytes(versions["old_instructions"]); (snap / "eval.md").write_bytes(versions["new_instructions"])
jobs = []
for item in json.loads(evals_file.read_text())["evals"]:
    d = output / f"eval-{item['id']}-{rb.slugify(item['name'])}"; d.mkdir()
    (d / "eval_metadata.json").write_text(json.dumps({"eval_id": item["id"], "eval_name": item["name"],
        "prompt": item["prompt"], "assertions": item["expectations"]}, indent=2))
    jobs += [(item, c, d / v / f"run-{k}") for k in range(1, runs + 1) for v, c in versions.items()]
with ThreadPoolExecutor(workers) as ex:
    errs = [e for e in ex.map(lambda j: job(*j), jobs) if e]
sys.exit(1 if errs else 0)
