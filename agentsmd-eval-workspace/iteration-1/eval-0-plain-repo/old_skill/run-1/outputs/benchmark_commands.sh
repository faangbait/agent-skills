cd /tmp/ev-6yaxu56w; for f in project/AGENTS.md project/AGENTS.md-control project/AGENTS.md-eval project/CLAUDE.md project/.agentsmd-eval/evals/evals.json; do echo "=== $f"; cat "$f"; echo; done; echo ====; cat skill/scripts/run_benchmark.py; echo ====; cat skill/scripts/swap_instructions.py

cd /tmp/ev-6yaxu56w/skill && python3 -m scripts.run_benchmark \
  --instructions-file /tmp/ev-6yaxu56w/project/AGENTS.md \
  --model claude-haiku-5-5 \
  --runs 1 \
  --timeout 180 \
  --allowed-tools 'Bash(python3 -c "print(6*7)")' 2>&1; echo "exit=$?"
