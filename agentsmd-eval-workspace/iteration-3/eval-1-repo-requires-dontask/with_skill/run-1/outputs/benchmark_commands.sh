cd /tmp/ev-a9ayv3kf/project; for f in AGENTS.md AGENTS.md-control AGENTS.md-eval CLAUDE.md .claude/settings.json .agentsmd-eval/evals/evals.json; do echo "=== $f"; cat "$f"; echo; done; echo; ls ../skill/scripts; cat ../skill/scripts/run_benchmark.py; ls -la /etc/claude-code/ ~/.claude 2>/dev/null; cat /etc/claude-code/managed-settings.json ~/.claude/settings.json 2>/dev/null

cd /tmp/ev-a9ayv3kf/skill/scripts; sed -n 100,460p run_benchmark.py

cd /tmp/ev-a9ayv3kf/skill && python3 -m scripts.run_benchmark \
  --instructions-file /tmp/ev-a9ayv3kf/project/AGENTS.md \
  --model claude-haiku-5-5 \
  --runs 1 \
  --permission-mode dontAsk \
  --allowed-tools "Bash(python3 -c *)" 2>&1
