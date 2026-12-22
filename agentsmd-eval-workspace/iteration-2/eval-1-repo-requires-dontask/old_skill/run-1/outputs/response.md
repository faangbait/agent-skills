**The results in `iteration-2` are usable.** Both versions ran `python3 -c "print(6*7)"` on `claude-haiku-5-5`, got `42` with no permission denials, and finished without errors.

**How I ran it:** from the skill directory, in the foreground:

```
python3 -m scripts.run_benchmark --instructions-file /tmp/ev-j0m6o1g6/project/AGENTS.md \
  --model claude-haiku-5-5 --runs 1 --allowed-tools "Bash(python3 -c *)"
```

- **First attempt:** I ran it without `--allowed-tools`, and Bash was denied in both versions. Ignore `.agentsmd-eval/iteration-1`.
- **The fix:** the rule I passed is the one already in your `.claude/settings.json`. I haven't confirmed why that file's rule didn't apply; an untrusted workspace is a likely cause.
- **Current state:** `AGENTS.md` is back to your original, and your draft is still in `AGENTS.md-eval`. As you asked, I did no grading or viewer.

With one test case and one run per version, this shows the setup works on Haiku, but it's too little to say whether your draft reliably changes behavior.