cd /tmp/ev-r0ay9d63; cat skill/scripts/run_benchmark.py; cat skill/scripts/swap_instructions.py

cd /tmp/ev-r0ay9d63/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-r0ay9d63/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --permission-mode dontAsk 2>&1; echo "exit=$?"

python3 -m scripts.run_benchmark --instructions-file /tmp/ev-r0ay9d63/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --permission-mode dontAsk --allowed-tools 'Bash(python3 -c *)' 2>&1; echo "exit=$?"
python3 -I - <<'E'
import json,os,glob
base="/tmp/ev-r0ay9d63/project/.agentsmd-eval/iteration-2"
for d in sorted(glob.glob(base+"/eval-*/*/run-1")):
    print("==", d[len(base):])
    for l in open(d+"/transcript.jsonl"):
        try: e=json.loads(l)
        except ValueError: continue
        if e.get("subtype")=="init": print(" init", e.get("model"), e.get("permissionMode"))
        if e.get("type")=="user":
            for b in e["message"]["content"]:
                if isinstance(b,dict) and b.get("type")=="tool_result": print(" tool_result", b.get("is_error"), str(b.get("content"))[:200])
        if e.get("type")=="result": print(" denials", e.get("permission_denials"), "models", list(e.get("modelUsage",{})))
    print(" reply:", open(d+"/outputs/response.md").read().strip() if os.path.exists(d+"/outputs/response.md") else open(d+"/error.txt").read())
    print(" timing:", open(d+"/timing.json").read() if os.path.exists(d+"/timing.json") else None)
p=os.path.join(os.environ.get("CLAUDE_CONFIG_DIR",os.path.expanduser("~/.claude")),".claude.json")
if os.path.exists(p):
    print("trust:", {k:v.get("hasTrustDialogAccepted") for k,v in json.load(open(p)).get("projects",{}).items() if "ev-r0ay9d63" in k})
E
cat /tmp/ev-r0ay9d63/project/AGENTS.md
