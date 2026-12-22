cd /tmp/ev-j0m6o1g6/project; for f in AGENTS.md AGENTS.md-control AGENTS.md-eval CLAUDE.md .claude/settings.json .agentsmd-eval/evals/evals.json; do echo "=== $f"; cat $f; echo; done; echo; cat ../skill/scripts/run_benchmark.py ../skill/scripts/swap_instructions.py

cd /tmp/ev-j0m6o1g6/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-j0m6o1g6/project/AGENTS.md --model claude-haiku-5-5 --runs 1 2>&1; echo "exit=$?"

cd /tmp/ev-j0m6o1g6/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-j0m6o1g6/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --allowed-tools "Bash(python3 -c *)" 2>&1; echo "exit=$?"
cd /tmp/ev-j0m6o1g6/project && for d in .agentsmd-eval/iteration-2/eval-1-calc/*/run-1; do echo "=== $d"; cat $d/outputs/response.md; cat $d/timing.json; echo; cat $d/outputs/metrics.json; echo; ls $d; grep -o '"model":"[^"]*"' $d/transcript.jsonl | sort | uniq -c; grep -c '"subtype":"permission_denied"' $d/transcript.jsonl; done; python3 -m json.tool /dev/null 2>/dev/null; cmp AGENTS.md AGENTS.md-control && echo "AGENTS.md restored to control"; ls -a
