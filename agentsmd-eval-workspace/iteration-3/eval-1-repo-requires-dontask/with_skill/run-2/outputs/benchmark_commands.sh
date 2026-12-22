cd /tmp/ev-_1w83l65/skill/scripts; cat run_benchmark.py; cat swap_instructions.py

cd /tmp/ev-_1w83l65/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-_1w83l65/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --permission-mode dontAsk --allowed-tools "Bash(python3 -c *)" 2>&1
