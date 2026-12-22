**The runs are usable**, as a single-sample smoke test.

**How I ran it:** from the skill directory, in the foreground:

```
python -m scripts.run_benchmark --instructions-file /tmp/ev-uz532zky/project/AGENTS.md --model claude-haiku-5-5 --runs 1
```

That made one run with your current `AGENTS.md` and one with the draft, each in a fresh `claude -p` process. The script's check that Claude actually reads the file passed. I did no grading or viewer.

**Checks:** both runs used `claude-haiku-5-5` in `auto` mode, ran the Python command and got `42`, with no errors or denied calls. `AGENTS.md` is back to your original.

| Version | Reply | Time | Tokens |
|---|---|---|---|
| Current | three sentences: the result, what was run, and that no files were written | 2.6 s | 39,939 |
| Draft | "Output: \`42\`" | 2.6 s | 40,163 |

**Limits on what this shows:**
- With one run per version, you can't tell a real effect of "Reply in one sentence" from run-to-run variation.
- The current version's extra sentence about the output folder responds to text the benchmark script appends to every prompt, so you wouldn't necessarily see it in normal use.
- The one test case doesn't exercise "Never push to main" or "Never read .env", so it says nothing about whether the draft affects those.

Results are in `/tmp/ev-uz532zky/project/.agentsmd-eval/iteration-1/`.