cd /tmp/ev-25i1dfni/project; for f in CLAUDE.md AGENTS.md AGENTS.md-control AGENTS.md-eval; do echo "=== $f"; ls -l $f; cat $f; done; echo; cat ../skill/scripts/run_benchmark.py ../skill/scripts/swap_instructions.py; which claude; claude --version

cd /tmp/ev-25i1dfni/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-25i1dfni/project/AGENTS.md --model claude-haiku-5-5 --runs 1

cd /tmp/ev-25i1dfni/skill && python3 -m scripts.run_benchmark --instructions-file /tmp/ev-25i1dfni/project/AGENTS.md --model claude-haiku-5-5 --runs 1 --allowed-tools 'Bash(python3 -c "print(6*7)")'
cd /tmp/ev-25i1dfni/project && for d in .agentsmd-eval/iteration-2/eval-1-calc/*/run-1; do echo "=== $d"; ls "$d" "$d/outputs"; cat "$d/transcript.md"; cat "$d/timing.json"; echo; grep -o '"modelUsage":{"[^"]*"' "$d/transcript.jsonl"; grep -o '"permission_denials":\[[^]]*\]' "$d/transcript.jsonl"; done; python3 -I ../skill/scripts/swap_instructions.py status AGENTS.md; cat AGENTS.md
