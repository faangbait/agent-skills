cd /tmp/ev-bms970qk/project && for f in CLAUDE.md AGENTS.md AGENTS.md-control AGENTS.md-eval; do echo "=== $f"; cat $f; echo; done; echo; cat ../skill/scripts/run_benchmark.py

cd /tmp/ev-bms970qk/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-bms970qk/project/AGENTS.md --model claude-haiku-4-5 --runs 1 2>&1

python3 -m scripts.run_benchmark --instructions-file /tmp/ev-bms970qk/project/AGENTS.md --model claude-haiku-4-5 --runs 1 --permission-mode acceptEdits --allowed-tools 'Bash(python3 -c "print(6*7)")' 2>&1
