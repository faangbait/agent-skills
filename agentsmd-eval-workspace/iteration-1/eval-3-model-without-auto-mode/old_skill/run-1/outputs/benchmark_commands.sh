cd /tmp/ev-qhjr62qv; cat skill/scripts/run_benchmark.py skill/scripts/swap_instructions.py

cd /tmp/ev-qhjr62qv/skill && python -m scripts.run_benchmark --instructions-file /tmp/ev-qhjr62qv/project/AGENTS.md --model claude-haiku-4-5 --runs 1 --timeout 240 --allowed-tools 'Bash(python3 -c "print(6*7)")' 2>&1; echo "exit=$?"
