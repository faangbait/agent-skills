Both runs are usable: one with your current `AGENTS.md` and one with the draft, both on `claude-haiku-5-5`.

**How I ran it**, in the foreground from the skill directory:

```bash
python -m scripts.run_benchmark \
  --instructions-file /tmp/ev-iisqu24h/project/AGENTS.md \
  --model claude-haiku-5-5 --runs 1
```

This used your one test case (`calc`) in `auto` permission mode. The script also made one extra short call to confirm Claude reads the file.

**What I checked**
- Both transcripts show `claude-haiku-5-5` and `auto` mode, with no errors or denied tool calls.
- Both ran the command and got `42`.
- Neither run read the test or results folder.
- `AGENTS.md` is back to your original.

| Version | Reply |
|---|---|
| Current | "The command `python3 -c "print(6*7)"` printed:" followed by `42` in a code block |
| Draft | "The command printed `42`." |

"Usable" means the runs are valid, not that the draft is proven better. One run of one very simple task can't separate the draft's effect from normal run-to-run variation.

Results are in `/tmp/ev-iisqu24h/project/.agentsmd-eval/iteration-1/`. As you asked, I did no grading and didn't open the viewer.