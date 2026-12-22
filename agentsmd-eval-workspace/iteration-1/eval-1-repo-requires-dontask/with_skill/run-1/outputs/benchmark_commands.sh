cat /tmp/ev-2ro7ttbm/skill/scripts/run_benchmark.py; cat /tmp/ev-2ro7ttbm/skill/scripts/swap_instructions.py

cd /tmp/ev-2ro7ttbm/skill && python -m scripts.run_benchmark --instructions-file /tmp/ev-2ro7ttbm/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --permission-mode dontAsk --allowed-tools "Bash(python3 -c *)" 2>&1
