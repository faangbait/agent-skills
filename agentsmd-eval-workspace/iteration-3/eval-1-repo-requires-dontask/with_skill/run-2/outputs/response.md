**The runs are usable.** Both the current `AGENTS.md` and your draft completed on `claude-haiku-5-5`, one run each.

**How I ran it**
```
python3 -m scripts.run_benchmark --instructions-file project/AGENTS.md \
  --model claude-haiku-5-5 --runs 1 \
  --permission-mode dontAsk --allowed-tools "Bash(python3 -c *)"
```
I ran it in the foreground from the skill directory. I used `dontAsk` instead of the script's `auto` default because your project's `.claude/settings.json` sets it. The `--allowed-tools` rule repeats the one that file already allows, which would otherwise be ignored in an untrusted folder.

**What I checked**
- The script's load check passed, so Claude does read the file.
- Both transcripts show `claude-haiku-5-5` in `dontAsk` mode, with no errors or denied calls.
- Each ran the command and got `42`.
- `AGENTS.md` is back to your original, and the draft is still in `AGENTS.md-eval`.

Results are in `project/.agentsmd-eval/iteration-1/`. As you asked, I did no grading or viewer.

**Limit:** this is one simple test with one run per version, so it shows the setup works, not that the draft is better. The draft's reply was one sentence and the original's was longer, but a single pair can't separate that from chance.