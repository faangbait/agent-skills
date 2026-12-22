cd /tmp/ev-11serceu/project; for f in AGENTS.md AGENTS.md-control AGENTS.md-eval CLAUDE.md .claude/settings.json .agentsmd-eval/evals/evals.json; do echo "=== $f"; cat "$f"; echo; done; echo ----; cat /tmp/ev-11serceu/skill/scripts/run_benchmark.py /tmp/ev-11serceu/skill/scripts/swap_instructions.py

cd /tmp/ev-11serceu/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-11serceu/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --timeout 180 --allowed-tools 'Bash(python3 -c "print(6*7)")'
