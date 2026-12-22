cd /tmp/ev-t1av5zkp/project; for f in CLAUDE.md AGENTS.md AGENTS.md-control AGENTS.md-eval .claude/settings.json .agentsmd-eval/evals/evals.json; do echo "=== $f"; cat "$f"; echo; done; ls -la . ; cat ../skill/scripts/run_benchmark.py; cat ../skill/scripts/swap_instructions.py

cd /tmp/ev-t1av5zkp/skill && python -m scripts.run_benchmark --instructions-file /tmp/ev-t1av5zkp/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --timeout 180
