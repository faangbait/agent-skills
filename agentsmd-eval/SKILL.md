---
name: agentsmd-eval
description: Measure AGENTS.md / user instructions performance. Use when users want to create a AGENTS.md/CLAUDE.md from scratch, edit, or optimize existing user instructions, run evals to test instructions, or benchmark instruction performance with variance analysis.
---

# AGENTS.md Evaluator

A skill for creating new user instructions and iteratively improving them.

At a high level, the process of creating an AGENTS.md goes like this:

- Decide what you want the AGENTS.md to do and roughly how it should do it
- Write a draft of the AGENTS.md
- Create a few test prompts and run an A/B test on them
- Help the user evaluate the results both qualitatively and quantitatively
  - While the runs happen in the background, draft some quantitative evals if there aren't any (if there are some, you can either use as is or modify if you feel something needs to change about them). Then explain them to the user (or if they already existed, explain the ones that already exist)
  - Use the `eval-viewer/generate_review.py` script to show the user the results for them to look at, and also let them look at the quantitative metrics
- Rewrite the instructions based on feedback from the user's evaluation of the results (and also if there are any glaring flaws that become apparent from the quantitative benchmarks)
- Repeat until you're satisfied
- Expand the test set and try again at larger scale

Your job when using this skill is to figure out where the user is in this process and then jump in and help them progress through these stages. So for instance, maybe they're like "I want to make an AGENTS.md for X". You can help narrow down what they mean, write a draft, write the test cases, figure out how they want to evaluate, run all the prompts, and repeat.

On the other hand, maybe they already have a draft of the AGENTS.md. In this case you can go straight to the eval/iterate part of the loop.

Of course, you should always be flexible and if the user is like "I don't need to run a bunch of evaluations, just vibe with me", you can do that instead.

Cool? Cool.

## Communicating with the user

The evaluator is liable to be used by people across a wide range of familiarity with coding jargon. If you haven't heard (and how could you, it's only very recently that it started), there's a trend now where the power of Claude is inspiring plumbers to open up their terminals, parents and grandparents to google "how to install npm". On the other hand, the bulk of users are probably fairly computer-literate.

So please pay attention to context cues to understand how to phrase your communication! In the default case, just to give you some idea:

- "evaluation" and "benchmark" are borderline, but OK
- for "JSON" and "assertion" you want to see serious cues from the user that they know what those things are before using them without explaining them

It's OK to briefly explain terms if you're in doubt, and feel free to clarify terms with a short definition if you're unsure if the user will get it.

---

## Creating an AGENTS.md file

### Capture Intent

Start by understanding the user's intent. The current conversation might already contain a workflow the user wants to capture (e.g., they say "add this to the AGENTS.md"). If so, extract answers from the conversation history first — the tools used, the sequence of steps, corrections the user made, input/output formats observed. The user may need to fill the gaps, and should confirm before proceeding to the next step.

1. What should this instruction direct Claude to do?
2. Should we set up test cases to verify the instruction works? Instructions with objectively verifiable outputs (file transforms, data extraction, code generation, fixed workflow steps) benefit from test cases. Instructions with subjective outputs (writing style, art) often don't need them.

### Interview and Research

Proactively ask questions about edge cases, expected changes in behavior, and success criteria. Wait to write test prompts until you've got this part ironed out.

Check available MCPs - if useful for research (searching docs, finding similar instructions, looking up best practices), research in parallel via subagents if available, otherwise inline. Come prepared with context to reduce burden on the user.

### Write the AGENTS.md

Write the draft to `AGENTS.md-eval`, not to `AGENTS.md` itself, so the original stays available as the baseline (see "How the A/B swap works" below for the setup command).

Based on the user interview, capture these components in context:

- **name**: The full path to the AGENTS.md file
- **description**: What the instructions should say. Note: currently Claude has a tendency to "undertrigger" instructions -- to not use them when they'd be useful. To combat this, please make the descriptions a little bit "pushy". So for instance, instead of "Run tests and formatter before committing changes.", you might write "Run tests and formatter before committing changes. The required commands are provided in a hook that triggers on `Edit()`, so always make changes using `Edit()` instead of `Bash()` or other tooling."
- **the context / reasons / expectations the user gave :)**

### Instruction Writing Guide

#### Progressive Disclosure

**Key patterns:**
- Keep AGENTS.md under 150 lines; if you're approaching this limit, add an additional layer of hierarchy along with clear pointers about where the model using the instruction should go next to follow up.
- Reference files clearly from AGENTS.md with guidance on when to read them
- For large reference files (>300 lines), include a table of contents

**Domain organization**: When an instruction supports multiple domains/frameworks, organize by variant:
```
cloud-deploy/
├── AGENTS.md
└── references/
    ├── aws.md
    ├── gcp.md
    └── azure.md
```
Claude reads only the relevant reference file.

#### Principle of Lack of Surprise

This goes without saying, but instructions must not contain malware, exploit code, or any content that could compromise system security. An instruction's contents should not surprise the user in their intent if described. Don't go along with requests to create misleading instructions or instructions designed to facilitate unauthorized access, data exfiltration, or other malicious activities. Things like a "roleplay as an XYZ" are OK though.

#### Writing Patterns

Prefer using the imperative form in instructions.

**Defining output formats** - You can do it like this:
```markdown
## Report structure
ALWAYS use this exact template:
# [Title]
## Executive summary
## Key findings
## Recommendations
```

**Examples pattern** - It's useful to include examples. You can format them like this (but if "Input" and "Output" are in the examples you might want to deviate a little):
```markdown
## Commit message format
**Example 1:**
Input: Added user authentication with JWT tokens
Output: feat(auth): implement JWT-based authentication
```

### Writing Style

Try to explain to the model why things are important in lieu of heavy-handed musty MUSTs. Use theory of mind and try to make the instructions general and not super-narrow to specific examples. Start by writing a draft and then look at it with fresh eyes and improve it.

### Test Cases

After writing the instructions draft, come up with 2-3 realistic test prompts — the kind of thing a real user would actually say. Share them with the user: [you don't have to use this exact language] "Here are a few test cases I'd like to try. Do these look right, or do you want to add more?" Then run them.

Save test cases to `<workspace>/evals/evals.json` (the workspace is described in the next section). Don't write assertions yet — just the prompts. You'll draft assertions in the next step while the runs are in progress.

```json
{
  "instructions_file": "/workspaces/code-deploy/AGENTS.md",
  "evals": [
    {
      "id": 1,
      "name": "short-descriptive-name",
      "prompt": "User's task prompt",
      "expected_output": "Description of expected result",
      "files": []
    }
  ]
}
```

See `references/schemas.md` for the full schema (including the `expectations` field, which holds the assertions you'll add later).

## Running and evaluating test cases

This section is one continuous sequence — don't stop partway through. Do NOT use `/skill-test` or any other testing skill.

Keep test cases and results in `.agentsmd-eval/`, in the same directory as the instructions file being tested. This is the `<workspace>` in the commands below. For an `AGENTS.md` in a subfolder, that means the subfolder, not the project root:

```
services/api/
├── AGENTS.md
└── .agentsmd-eval/
    ├── evals/evals.json    - test cases and their assertions
    ├── iteration-1/        - results
    └── iteration-2/
```

These files have long-term value: rerunning the same test cases after a later edit shows whether something that used to work has regressed. So don't put them in a temp directory or outside the repository. If `.agentsmd-eval/` already exists, start from its test cases and continue its iteration numbering.

Use the bundled `run_benchmark.py` rather than writing your own runner. It keeps runs from being influenced by these files, by denying access to them and collecting each run's output elsewhere until it finishes.

Run the `python -m scripts.*` commands below from this skill's directory, with absolute paths.

### How the A/B swap works

Claude only reads instructions from their real path, so the two versions take turns there:

| File | Purpose |
|---|---|
| `AGENTS.md` | What Claude reads. Its content is swapped during a benchmark and put back afterwards. |
| `AGENTS.md-control` | The version the user started with. Empty means there was no file. |
| `AGENTS.md-eval` | The draft being tested. **Make all edits here.** |

The side files are named after the real file, so `CLAUDE.md` gets `CLAUDE.md-control` and `CLAUDE.md-eval`. If `CLAUDE.md` is a symlink to `AGENTS.md`, they are named after `AGENTS.md`.

Create them before writing or changing any instructions:

```bash
python -m scripts.swap_instructions init <instructions-file>
```

Don't run test prompts in subagents. A subagent inherits the instructions its parent session loaded, so it never sees the swap and both versions would score the same. `run_benchmark.py` starts a new `claude -p` process for every run instead. It finishes all the control runs before swapping in the eval version.

While a benchmark runs, any other session started in the project gets whichever version is live. Tell the user before you start, especially if the file is a user-level one such as `~/.claude/CLAUDE.md`, which affects all their projects.

### Step 1: Run both versions

```bash
python -m scripts.run_benchmark \
  --instructions-file <instructions-file> \
  --model <model-id-powering-this-session>
```

Run it in the background. It does 3 runs per test case per version by default (`--runs`), so tell the user roughly how many Claude runs that is. It reads `<workspace>/evals/evals.json` and writes to the next `<workspace>/iteration-<N>/`. Other options:

- `--project-root`: where to start Claude, if that isn't the instructions file's directory (e.g. for `.claude/CLAUDE.md` or a user-level file). For an `AGENTS.md` in a subfolder, keep the default: Claude started at the project root doesn't load it at startup.
- `--permission-mode`: defaults to `auto`. Keep the default unless something already in place demands stricter controls, such as the user's instructions, an AGENTS.md or CLAUDE.md, or Claude settings (project, user or managed) that set a stricter `permissions.defaultMode` or disable auto mode. Check before the first run, because this option overrides `defaultMode`. If stricter controls are required, pass the mode they name, or `dontAsk` if they don't name one, and tell the user what required it. In that case, also pass `--allowed-tools` from the first run for the commands the tests need that the settings already allow, because a project's own allow rules are ignored in folders that haven't been trusted (such as a fresh copy). Don't tighten the mode out of general caution: runs can't answer a permission prompt, so commands the user would have approved get denied.
- `--allowed-tools`: commands to pre-approve, e.g. `"Bash(npm test:*)"`. The script warns about denied calls; if they affected the task, allow those commands and rerun, because otherwise you're measuring permissions rather than instructions. Keep rules narrow (auto mode ignores broad ones such as `Bash(*)`) and agree the list with the user.

The configurations are named `old_instructions` and `new_instructions`, or `without_instructions` and `with_instructions` if there was no file to begin with. Each run directory (`eval-<id>-<name>/<configuration>/run-<k>/`) contains `outputs/`, `transcript.md` and `timing.json`. Claude's final reply is saved as `outputs/response.md`. The tested versions are saved in `iteration-<N>/instructions/`.

**If the script says Claude doesn't read the file**, fix that first; no edit to the file can have any effect until then. The usual cause is an `AGENTS.md` beside a `CLAUDE.md` that doesn't import it with `@AGENTS.md`.

**If a test case changes project files:** runs share the project directory, so each one is told to put a modified copy in its output directory. This is a request, not a sandbox. For tasks that must change the project in place, or that could reach something outside it (pushing to a remote, deploying), benchmark a disposable copy of the project. Pass `--evals` and `--output` paths in the original `.agentsmd-eval/` so that the results are still kept.

**If the script reports that auto mode is unavailable**, Claude fell back to Manual mode (reported as `default`), which denies file changes and most commands. The script normally stops before running anything; if it only warns, don't grade those runs. Rerun with a `--model` that supports auto mode. If the user needs that model, or settings disable auto mode, choose a mode explicitly with `--permission-mode` (`acceptEdits` plus `--allowed-tools` unless something demands stricter).

**If the script warns that a transcript mentions `.agentsmd-eval/`**, read that transcript. If the run saw assertions or earlier results, leave it out of the comparison.

**If a benchmark is killed** and the wrong version is left in place, run `python -m scripts.swap_instructions restore <instructions-file>`.

### Step 2: While runs are in progress, draft assertions

Don't just wait for the runs to finish — you can use this time productively. Draft quantitative assertions for each test case and explain them to the user. If assertions already exist in `evals/evals.json`, review them and explain what they check.

Good assertions are objectively verifiable and have descriptive names — they should read clearly in the benchmark viewer so someone glancing at the results immediately understands what each one checks. Focus on behavior the instructions are meant to change; something Claude does anyway will pass in both versions. Subjective instructions (writing style, design quality) are better evaluated qualitatively — don't force assertions onto things that need human judgment.

Add the assertions to `expectations` in `evals/evals.json` and to `assertions` in each `eval_metadata.json`. Also explain to the user what they'll see in the viewer — both the qualitative outputs and the quantitative benchmark.

### Step 3: Grade, aggregate, and launch the viewer

Once all runs are done:

1. **Grade each run** — spawn a grader subagent (or grade inline) that reads `agents/grader.md` and evaluates each assertion against the outputs. Subagents are fine here, since grading doesn't depend on the swap. Skip runs that contain an `error.txt`, and rerun them if there are more than a few. Save results to `grading.json` in each run directory. The grading.json expectations array must use the fields `text`, `passed`, and `evidence` (not `name`/`met`/`details` or other variants) — the viewer depends on these exact field names. For assertions that can be checked programmatically, write and run a script rather than eyeballing it — scripts are faster, more reliable, and can be reused across iterations.

2. **Aggregate into benchmark**:
   ```bash
   python -m scripts.aggregate_benchmark <workspace>/iteration-<N> --instructions-file <instructions-file>
   ```
   This produces `benchmark.json` and `benchmark.md` with pass_rate, time, and tokens for each configuration, with mean ± stddev and the delta (new minus old). If generating benchmark.json manually, see `references/schemas.md` for the exact schema the viewer expects.

3. **Do an analyst pass** — read the benchmark data and surface patterns the aggregate stats might hide. See `agents/analyzer.md` (the "Analyzing Benchmark Results" section) for what to look for — things like assertions that always pass regardless of the instructions (non-discriminating), high-variance evals (possibly flaky), and time/token tradeoffs.

4. **Launch the viewer** with both qualitative outputs and quantitative data:
   ```bash
   nohup python eval-viewer/generate_review.py \
     <workspace>/iteration-<N> \
     --instructions-file <instructions-file> \
     --benchmark <workspace>/iteration-<N>/benchmark.json \
     > /dev/null 2>&1 &
   VIEWER_PID=$!
   ```
   For iteration 2+, also pass `--previous-workspace <workspace>/iteration-<N-1>`.

   **Cowork / headless environments:** If `webbrowser.open()` is not available or the environment has no display, use `--static <output_path>` to write a standalone HTML file instead of starting a server. Feedback will be downloaded as a `feedback.json` file when the user clicks "Submit All Reviews". After download, copy `feedback.json` into the iteration directory for the next iteration to pick up.

   Please use generate_review.py to create the viewer; there's no need to write custom HTML. Get it in front of the user before you start revising the instructions yourself.

5. **Tell the user** something like: "I've opened the results in your browser. There are two tabs — 'Outputs' lets you click through each test case and leave feedback, 'Benchmark' shows the quantitative comparison. When you're done, come back here and let me know."

### What the user sees in the viewer

The "Outputs" tab shows one run at a time:
- **Prompt**: the task that was given, and which version of the instructions was live
- **Output**: Claude's reply and the files it produced, rendered inline where possible
- **Previous Output** (iteration 2+): collapsed section showing last iteration's output
- **Formal Grades** (if grading was run): collapsed section showing assertion pass/fail
- **Feedback**: a textbox that auto-saves as they type
- **Previous Feedback** (iteration 2+): their comments from last time, shown below the textbox

The "Benchmark" tab shows the stats summary: pass rates, timing, and token usage for each configuration, with per-eval breakdowns and analyst observations.

Navigation is via prev/next buttons or arrow keys. When done, they click "Submit All Reviews" which saves all feedback to `feedback.json`.

### Step 4: Read the feedback

When the user tells you they're done, read `feedback.json`:

```json
{
  "reviews": [
    {"run_id": "eval-1-new-module-new_instructions-run-1", "feedback": "missing the license header", "timestamp": "..."},
    {"run_id": "eval-2-fix-bug-new_instructions-run-1", "feedback": "", "timestamp": "..."}
  ],
  "status": "complete"
}
```

Empty feedback means the user thought it was fine. Focus your improvements on the test cases where the user had specific complaints.

Kill the viewer server when you're done with it:

```bash
kill $VIEWER_PID 2>/dev/null
```

---

## Improving the instructions

This is the heart of the loop. You've run the test cases, the user has reviewed the results, and now you need to make the instructions better based on their feedback.

### How to think about improvements

1. **Generalize from the feedback.** Instructions files are loaded into every session, for every kind of task. Here you and the user are iterating on only a few examples over and over again because it helps move faster. The user knows these examples in and out and it's quick for them to assess new outputs. But if the instructions work only for those examples, they're useless. Rather than put in fiddly overfitty changes, or oppressively constrictive MUSTs, if there's some stubborn issue, you might try branching out and using different metaphors, or recommending different patterns of working. It's relatively cheap to try and maybe you'll land on something great.

2. **Keep the instructions lean.** Every line costs tokens in every session, including the ones it has nothing to do with. Remove things that aren't pulling their weight. Make sure to read the transcripts, not just the final outputs — if it looks like the instructions are making the model waste a bunch of time doing things that are unproductive, you can try getting rid of the parts that are making it do that and seeing what happens.

3. **Explain the why.** Try hard to explain the **why** behind everything you're asking the model to do. Today's LLMs are *smart*. They have good theory of mind and when given a good harness can go beyond rote instructions and really make things happen. Even if the feedback from the user is terse or frustrated, try to actually understand the task and why the user is writing what they wrote, and what they actually wrote, and then transmit this understanding into the instructions. If you find yourself writing ALWAYS or NEVER in all caps, or using super rigid structures, that's a yellow flag — if possible, reframe and explain the reasoning so that the model understands why the thing you're asking for is important. That's a more humane, powerful, and effective approach.

4. **Look for repeated work across test cases.** Read the transcripts from the test runs and notice if the runs all independently wrote similar helper scripts or took the same multi-step approach to something. If all 3 test cases resulted in Claude writing its own `seed_db.py`, that's a strong signal the project should include that script. Write it once, put it with the project's other scripts, and have the instructions point to it. This saves every future session from reinventing the wheel.

Take your time and really mull things over. I'd suggest writing a draft revision and then looking at it anew and making improvements. Really do your best to get into the head of the user and understand what they want and need.

### The iteration loop

After reviewing the feedback:

1. Apply your improvements to `AGENTS.md-eval`
2. Rerun all test cases into a new `iteration-<N+1>/` directory. The baseline stays the version the user started with. To compare against the previous iteration instead, run a separate benchmark on a copy of the project whose `AGENTS.md` is `iteration-<N>/instructions/eval.md`; don't overwrite `AGENTS.md-control`, which is the user's original.
3. Launch the reviewer with `--previous-workspace` pointing at the previous iteration
4. Wait for the user to review and tell you they're done
5. Read the new feedback, improve again, repeat

Keep going until:
- The user says they're happy
- The feedback is all empty (everything looks good)
- You're not making meaningful progress

### Apply the result

Show the user the diff between `AGENTS.md-control` and `AGENTS.md-eval` along with the scores. Once they've chosen a version:

```bash
python -m scripts.swap_instructions finish <instructions-file> --keep eval   # or: --keep control
```

This installs the chosen version and leaves the other one on disk. Add `--discard` to delete that too, if the user agrees. Sessions that are already open keep the old instructions until they're restarted.

If the project is in a Git repository, suggest committing `.agentsmd-eval/` together with the changed instructions file. Transcripts record everything the runs read and every command's output, so check them for secrets and personal data first. If the user wants a smaller commit, `evals/` and each iteration's `benchmark.json`, `benchmark.md` and `instructions/` matter most. Don't commit the `-control` and `-eval` files.

---

## Advanced: Blind comparison

For situations where you want a more rigorous comparison between two versions of the instructions (e.g., the user asks "is the new version actually better?"), there's a blind comparison system. Read `agents/comparator.md` and `agents/analyzer.md` for the details. The basic idea is: give two outputs to an independent agent without telling it which is which, and let it judge quality. Then analyze why the winner won. Copy the outputs to neutral paths such as `A/` and `B/` first, because the run directories name the version.

This is optional, requires subagents, and most users won't need it. The human review loop is usually sufficient.

---

## Advanced: Pointer optimization

Instructions files are always loaded, so there's no trigger to tune for the file itself. But if you've moved details into reference files, Claude has to decide when to open them, based on a **pointer** in the instructions file: "Before deploying to AWS, read `references/aws.md`". If Claude misses a reference file when it matters, or opens it when it doesn't, offer to optimize the pointer. Skip this section if there are no reference files.

### Step 1: Generate trigger eval queries

Pick one reference file and create 20 eval queries — a mix of should-trigger (Claude should open the file) and should-not-trigger. Save as JSON in the workspace:

```json
[
  {"query": "the user prompt", "should_trigger": true},
  {"query": "another prompt", "should_trigger": false}
]
```

The queries must be realistic and something a user would actually type in this project. Not abstract requests, but requests that are concrete and specific and have a good amount of detail: file paths, error messages, service names, a little bit of backstory. Some might be in lowercase or contain abbreviations or typos or casual speech. Use a mix of different lengths, and focus on edge cases rather than making them clear-cut (the user will get a chance to sign off on them).

Bad: `"Deploy the app"`, `"Fix the bug"`

Good: `"ok the hotfix for the checkout timeout is merged, can you get it out to eu-west before the 3pm call? staging looked fine this morning"`

For the **should-trigger** queries (8-10), think about coverage: different phrasings of the same intent, including cases where the user doesn't name the topic but clearly needs the file.

For the **should-not-trigger** queries (8-10), the most valuable ones are the near-misses — queries that share keywords or concepts with the reference file but actually need something different. "Write a fibonacci function" as a negative test for a deployment guide is too easy; "rename the deploy() helper in utils.py" is genuinely tricky.

### Step 2: Review with user

1. Read the template from `assets/eval_review.html`
2. Replace the placeholders:
   - `__EVAL_DATA_PLACEHOLDER__` → the JSON array of eval items (no quotes around it — it's a JS variable assignment)
   - `__REFERENCE_FILE_PLACEHOLDER__` → the reference file's path
   - `__POINTER_PLACEHOLDER__` → the current pointer text
3. Write to a temp file (e.g., `/tmp/eval_review.html`) and open it for the user
4. The user can edit queries, toggle should-trigger, add/remove entries, then click "Export Eval Set"
5. The file downloads to `~/Downloads/eval_set.json` — check the Downloads folder for the most recent version in case there are multiple (e.g., `eval_set (1).json`)

This step matters — bad eval queries lead to bad pointers.

### Step 3: Run the optimization loop

```bash
python -m scripts.run_pointer_loop \
  --eval-set <path-to-trigger-eval.json> \
  --instructions-file <instructions-file> \
  --reference-file references/aws.md \
  --model <model-id-powering-this-session> \
  --max-iterations 5 \
  --verbose
```

Write `--reference-file` exactly as it appears in the instructions. By default the pointer is the one line that mentions that path; if it spans several lines or the path appears more than once, pass the exact text with `--pointer`. Use the model ID from your system prompt so the test matches what the user actually experiences. To score a pointer without rewriting it, use `scripts.run_pointer_eval`.

Run it in the background and give the user updates on which iteration it's on and what the scores look like. The loop starts from `AGENTS.md-eval` and swaps each candidate in the same way as the benchmark. It splits the eval set into 60% train and 40% held-out test, runs each query 3 times to get a reliable trigger rate, then calls Claude to propose improvements based on what failed, up to 5 times. It stops early once every train query passes. It writes an HTML report and returns JSON with `best_pointer` — selected by test score rather than train score to avoid overfitting.

A query counts as triggered only if Claude's *first* tool call opens the reference file. If the scores look too low, check whether Claude looks around the project before opening it.

### Step 4: Apply the result

Replace the pointer in `AGENTS.md-eval` with `best_pointer`. Show the user before/after and report the scores, then continue with the iteration loop or "Apply the result" above.

---

## Environments without the `claude` CLI

The benchmark and pointer optimization both need `claude -p`. Where it isn't available (e.g. Claude.ai), you can't compare versions fairly: you've already read the instructions, so you can't act as the baseline. Follow the draft instructions yourself on each test prompt, show the user the results in the conversation, and ask for feedback. Say plainly that this is a sanity check, not a benchmark.

---

## Reference files

The agents/ directory contains instructions for specialized subagents. Read them when you need to spawn the relevant subagent.

- `agents/grader.md` — How to evaluate assertions against outputs
- `agents/comparator.md` — How to do blind A/B comparison between two outputs
- `agents/analyzer.md` — How to analyze why one version beat another

The references/ directory has additional documentation:
- `references/schemas.md` — JSON structures for evals.json, grading.json, etc.

---

Repeating one more time the core loop here for emphasis:

- Figure out what the instructions should achieve
- Run `swap_instructions init`, then draft or edit `AGENTS.md-eval`
- Benchmark it against `AGENTS.md-control` with `run_benchmark.py`
- With the user, evaluate the outputs:
  - Create benchmark.json and run `eval-viewer/generate_review.py` to help the user review them
  - Run quantitative evals
- Repeat until you and the user are satisfied
- Install the chosen version with `swap_instructions finish`

Please add steps to your TodoList, if you have such a thing, to make sure you don't forget.

Good luck!
