The runs are usable: both versions completed on `claude-haiku-5-5`, with no errors or denied tool calls.

**How I ran it**, from the skill directory, in the foreground:

```bash
python3 -m scripts.run_benchmark --instructions-file /tmp/ev-twhtxh7q/project/AGENTS.md \
  --model claude-haiku-5-5 --runs 1
```

This ran your one test case (`calc`) once with the current `AGENTS.md` and once with the draft, each in a fresh `claude -p` session in `auto` mode. The script's check that Claude actually reads the file passed.

**What I checked:**
- The transcripts show Haiku was the only model used in both task runs, and both ran the Bash command and got `42`.
- `AGENTS.md` is back to matching `AGENTS.md-control`.

**What came out** (I didn't grade it):

| Version | Reply |
|---|---|
| Current | "The command printed `42`." plus a second paragraph saying no files were created or project files touched |
| Draft ("Reply in one sentence.") | "The command printed `42`." |

This fits the draft working, but one run of one simple prompt can't show how reliably it does. The extra paragraph in the current version's reply may also be prompted by the runner, which tells every run to leave the project unchanged.

Results are in `/tmp/ev-twhtxh7q/project/.agentsmd-eval/iteration-1/`. As you asked, I did no grading and didn't open the viewer.