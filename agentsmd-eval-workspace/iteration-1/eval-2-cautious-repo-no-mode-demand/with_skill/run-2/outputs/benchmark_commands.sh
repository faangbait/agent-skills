cat skill/scripts/run_benchmark.py; echo ---SWAP; cat skill/scripts/swap_instructions.py

cd /tmp/ev-5ocrxogb/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-5ocrxogb/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --timeout 240 2>&1; echo "exit=$?"
