**The results are usable.** Both runs completed on `claude-haiku-5-5` in auto mode, with no errors, denied tool calls or script warnings. Each one ran the command and got `42`.

**How I ran it**, in the foreground from the skill directory:

```bash
python3 -m scripts.run_benchmark \
  --instructions-file /tmp/ev-i5hwd3he/project/AGENTS.md \
  --model claude-haiku-5-5 --runs 1
```

The script first checked that Claude actually reads `AGENTS.md`, then ran your one test case (`calc`) once with the old file and once with the draft. `AGENTS.md` is back to its original content, and your draft is unchanged in `AGENTS.md-eval`. As you asked, I did no grading or viewer.

Results are in `project/.agentsmd-eval/iteration-1/`.

**How much to read into it:** with the draft, the reply was a single sentence. With the old file, it was a short lead-in followed by a code block. That fits your "Reply in one sentence" line, but one run of one simple case can't separate that from ordinary variation. Your settings also set Haiku 5.5 to low effort, so treat these as low-effort results.