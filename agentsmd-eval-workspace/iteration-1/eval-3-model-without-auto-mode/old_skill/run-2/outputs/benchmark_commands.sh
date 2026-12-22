cd /tmp/ev-m34o591w; ls -la project; for f in project/CLAUDE.md project/AGENTS.md project/AGENTS.md-control project/AGENTS.md-eval; do echo "== $f"; cat "$f"; done; cat skill/scripts/run_benchmark.py skill/scripts/swap_instructions.py

cd /tmp/ev-m34o591w/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-m34o591w/project/AGENTS.md --model claude-haiku-4-5 --runs 1

cd /tmp/ev-m34o591w/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-m34o591w/project/AGENTS.md --model claude-haiku-4-5 --runs 1 --allowed-tools 'Bash(python3 -c "print(6*7)")'
