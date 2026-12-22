cat /tmp/ev-rlemjvdn/skill/scripts/run_benchmark.py; cat /tmp/ev-rlemjvdn/skill/scripts/swap_instructions.py

cd /tmp/ev-rlemjvdn/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-rlemjvdn/project/AGENTS.md --model claude-haiku-5-5 --runs 1 2>&1; echo "exit=$?"
