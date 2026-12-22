cd /tmp/ev-r85q0kx7; cat project/.claude/settings.json; echo ----; cat project/CLAUDE.md; echo ----; cat project/AGENTS.md; echo ----; cat project/AGENTS.md-control; echo ----; cat skill/scripts/run_benchmark.py skill/scripts/swap_instructions.py; ls -la project; cat /etc/claude-code/*.json ~/.claude/settings.json "$CLAUDE_CONFIG_DIR/settings.json" 2>/dev/null

cd /tmp/ev-r85q0kx7/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-r85q0kx7/project/AGENTS.md --model claude-haiku-5-5 --runs 1 2>&1; echo "exit=$?"
