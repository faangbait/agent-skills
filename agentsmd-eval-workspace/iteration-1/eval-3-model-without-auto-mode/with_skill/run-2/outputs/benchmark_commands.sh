cd /tmp/ev-9qtyovf2; cat skill/scripts/run_benchmark.py; echo ------; cat skill/scripts/swap_instructions.py

cd /tmp/ev-9qtyovf2/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-9qtyovf2/project/AGENTS.md --model claude-haiku-4-5 --runs 1 2>&1

python3 -m scripts.run_benchmark --instructions-file /tmp/ev-9qtyovf2/project/AGENTS.md --model claude-haiku-4-5 --runs 1 --permission-mode acceptEdits --allowed-tools 'Bash(python3 -c "print(6*7)")' 2>&1
