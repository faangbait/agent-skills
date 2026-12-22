cd /tmp/ev-kmar6_7e/skill/scripts; cat run_benchmark.py swap_instructions.py

cd /tmp/ev-kmar6_7e/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-kmar6_7e/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --timeout 180 --allowed-tools 'Bash(python3 -c "print(6*7)")' 2>&1
