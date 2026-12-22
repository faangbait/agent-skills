cd /tmp/ev-uc450sqq/project; for f in CLAUDE.md AGENTS.md AGENTS.md-control AGENTS.md-eval .agentsmd-eval/evals/evals.json; do echo "== $f"; cat "$f"; echo; done; cat ../skill/scripts/run_benchmark.py

cd /tmp/ev-uc450sqq/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-uc450sqq/project/AGENTS.md --model claude-haiku-4-5 --runs 1

cd /tmp/ev-uc450sqq/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-uc450sqq/project/AGENTS.md --model claude-haiku-4-5 --runs 1 --permission-mode acceptEdits --allowed-tools 'Bash(python3 -c "print(6*7)")'
