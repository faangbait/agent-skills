cd /tmp/ev-twhtxh7q; cat skill/scripts/run_benchmark.py; cat skill/scripts/swap_instructions.py

cd /tmp/ev-twhtxh7q/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-twhtxh7q/project/AGENTS.md --model claude-haiku-5-5 --runs 1 2>&1; echo "exit=$?"
