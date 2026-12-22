find /etc/claude-code/.claude; ls -a /tmp/ev-kg7kwwz_/project; cd /tmp/ev-kg7kwwz_/skill && timeout 590 python3 -m scripts.run_benchmark --instructions-file /tmp/ev-kg7kwwz_/project/AGENTS.md --model claude-haiku-4-5 --runs 1 --timeout 180 2>&1

cd /tmp/ev-kg7kwwz_/skill && timeout 590 python3 -m scripts.run_benchmark --instructions-file /tmp/ev-kg7kwwz_/project/AGENTS.md --model claude-haiku-4-5 --runs 1 --timeout 180 --permission-mode acceptEdits --allowed-tools 'Bash(python3 -c "print(6*7)")' 2>&1
