cd /tmp/ev-yo4x5mxy/project; for f in AGENTS.md AGENTS.md-control AGENTS.md-eval CLAUDE.md .claude/settings.json .agentsmd-eval/evals/evals.json; do echo "=== $f"; cat $f; echo; done; echo ====; cat /tmp/ev-yo4x5mxy/skill/scripts/run_benchmark.py

cd /tmp/ev-yo4x5mxy/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-yo4x5mxy/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --permission-mode dontAsk 2>&1

cd /tmp/ev-yo4x5mxy/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-yo4x5mxy/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --permission-mode dontAsk --allowed-tools "Bash(python3 -c *)" 2>&1
