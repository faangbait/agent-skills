The runs are usable: both finished on `claude-haiku-5-5` in auto mode, with no errors or denied tool calls, and each ran the command and got `42`.

**How I ran it**, from the skill directory, in the foreground:

```bash
python3 -m scripts.run_benchmark \
  --instructions-file /tmp/ev-rlemjvdn/project/AGENTS.md \
  --model claude-haiku-5-5 --runs 1
```

That was one test case, run once with your current `AGENTS.md` and once with the draft, after the script's check that Claude actually reads the file. I kept the default auto permission mode. `AGENTS.md` is back to its original content. I did no grading and opened no viewer.

Results are in `/tmp/ev-rlemjvdn/project/.agentsmd-eval/iteration-1/`.

**What they can tell you:** the setup works, but one run of one simple prompt says little about the draft. The draft's reply was still two sentences despite "Reply in one sentence": "The output is `42`. The command ran with no files changed."

The second sentence may come from the benchmark itself, which adds a note to each prompt about not changing project files. Test more prompts with several runs each before judging whether Haiku follows the rule.