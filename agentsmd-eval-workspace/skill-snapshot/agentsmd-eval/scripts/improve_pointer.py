"""Improve a pointer in an instructions file based on eval results.

Takes eval results (from run_pointer_eval.py) and generates an improved pointer
by calling `claude -p` as a subprocess (same auth pattern as run_pointer_eval.py —
uses the session's Claude Code auth, no separate ANTHROPIC_API_KEY needed).
"""

import json
import os
import re
import subprocess
from pathlib import Path


def _call_claude(prompt: str, model: str | None, timeout: int = 300) -> str:
    """Run `claude -p` with the prompt on stdin and return the text response.

    Prompt goes over stdin (not argv) because it embeds the full reference
    file and can easily exceed comfortable argv length.
    """
    cmd = ["claude", "-p", "--output-format", "text"]
    if model:
        cmd.extend(["--model", model])

    # Remove CLAUDECODE env var to allow nesting claude -p inside a
    # Claude Code session. The guard is for interactive terminal conflicts;
    # programmatic subprocess usage is safe. Same pattern as run_pointer_eval.py.
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}

    result = subprocess.run(
        cmd,
        input=prompt,
        capture_output=True,
        text=True,
        env=env,
        timeout=timeout,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"claude -p exited {result.returncode}\nstderr: {result.stderr}"
        )
    return result.stdout


def improve_pointer(
    reference_file: str,
    reference_content: str,
    current_pointer: str,
    eval_results: dict,
    history: list[dict],
    model: str,
    test_results: dict | None = None,
    log_dir: Path | None = None,
    iteration: int | None = None,
) -> str:
    """Call Claude to improve the pointer based on eval results."""
    failed_triggers = [
        r for r in eval_results["results"]
        if r["should_trigger"] and not r["pass"]
    ]
    false_triggers = [
        r for r in eval_results["results"]
        if not r["should_trigger"] and not r["pass"]
    ]

    # Build scores summary
    train_score = f"{eval_results['summary']['passed']}/{eval_results['summary']['total']}"
    if test_results:
        test_score = f"{test_results['summary']['passed']}/{test_results['summary']['total']}"
        scores_summary = f"Train: {train_score}, Test: {test_score}"
    else:
        scores_summary = f"Train: {train_score}"

    prompt = f"""You are optimizing a pointer in a project's instructions file (AGENTS.md or CLAUDE.md). The instructions file is loaded into every Claude Code session. To keep it short, details live in separate reference files, and a "pointer" is the text in the instructions file that tells Claude when to open one of them.

This pointer leads to "{reference_file}". When a user sends a query, Claude decides whether to open that file based solely on the pointer. Your goal is to write a pointer that leads Claude to open the file for relevant queries, and not for irrelevant ones.

Here's the current pointer:
<current_pointer>
"{current_pointer}"
</current_pointer>

Current scores ({scores_summary}):
<scores_summary>
"""
    if failed_triggers:
        prompt += "FAILED TO TRIGGER (should have triggered but didn't):\n"
        for r in failed_triggers:
            prompt += f'  - "{r["query"]}" (triggered {r["triggers"]}/{r["runs"]} times)\n'
        prompt += "\n"

    if false_triggers:
        prompt += "FALSE TRIGGERS (triggered but shouldn't have):\n"
        for r in false_triggers:
            prompt += f'  - "{r["query"]}" (triggered {r["triggers"]}/{r["runs"]} times)\n'
        prompt += "\n"

    if history:
        prompt += "PREVIOUS ATTEMPTS (do NOT repeat these — try something structurally different):\n\n"
        for h in history:
            train_s = f"{h.get('train_passed', h.get('passed', 0))}/{h.get('train_total', h.get('total', 0))}"
            test_s = f"{h.get('test_passed', '?')}/{h.get('test_total', '?')}" if h.get('test_passed') is not None else None
            score_str = f"train={train_s}" + (f", test={test_s}" if test_s else "")
            prompt += f'<attempt {score_str}>\n'
            prompt += f'Pointer: "{h["pointer"]}"\n'
            if "results" in h:
                prompt += "Train results:\n"
                for r in h["results"]:
                    status = "PASS" if r["pass"] else "FAIL"
                    prompt += f'  [{status}] "{r["query"][:80]}" (triggered {r["triggers"]}/{r["runs"]})\n'
            if h.get("note"):
                prompt += f'Note: {h["note"]}\n'
            prompt += "</attempt>\n\n"

    prompt += f"""</scores_summary>

Content of {reference_file} (for context on what it covers):
<reference_content>
{reference_content}
</reference_content>

Based on the failures, write a new and improved pointer that is more likely to trigger correctly. When I say "based on the failures", it's a bit of a tricky line to walk because we don't want to overfit to the specific cases you're seeing. So what I DON'T want you to do is produce an ever-expanding list of specific queries that this file should or shouldn't be opened for. Instead, try to generalize from the failures to broader categories of user intent and situations where the file would be useful or not useful. The reason for this is twofold:

1. Avoid overfitting
2. The list might get loooong and it's loaded into EVERY session along with the rest of the instructions, so we don't want to blow too much space on any given pointer.

Concretely, your pointer should not be more than about 100-200 words, even if that comes at the cost of accuracy. There is a hard limit of 1024 characters, so stay comfortably under it.

Here are some tips that we've found to work well in writing these pointers:
- Include the exact path "{reference_file}"; without it Claude can't find the file.
- Phrase it in the imperative -- "Read X before doing Y" rather than "X describes Y"
- Focus on the user's intent, what they are trying to achieve, vs. how the reference file is organized.
- The pointer replaces the current one in the middle of the instructions file, so keep its markdown form (e.g. if it's a list item, stay a single list item).
- If you're getting lots of failures after repeated attempts, change things up. Try different sentence structures or wordings.

I'd encourage you to be creative and mix up the style in different iterations since you'll have multiple opportunities to try different approaches and we'll just grab the highest-scoring one at the end. 

Please respond with only the new pointer text in <new_pointer> tags, nothing else."""

    text = _call_claude(prompt, model)

    match = re.search(r"<new_pointer>(.*?)</new_pointer>", text, re.DOTALL)
    pointer = match.group(1).strip().strip('"') if match else text.strip().strip('"')

    transcript: dict = {
        "iteration": iteration,
        "prompt": prompt,
        "response": text,
        "parsed_pointer": pointer,
        "char_count": len(pointer),
        "over_limit": len(pointer) > 1024,
    }

    # Safety net: the prompt already states the 1024-char hard limit, but if
    # the model blew past it anyway, make one fresh single-turn call that
    # quotes the too-long version and asks for a shorter rewrite. (The old
    # SDK path did this as a true multi-turn; `claude -p` is one-shot, so we
    # inline the prior output into the new prompt instead.)
    if len(pointer) > 1024:
        shorten_prompt = (
            f"{prompt}\n\n"
            f"---\n\n"
            f"A previous attempt produced this pointer, which at "
            f"{len(pointer)} characters is over the 1024-character hard limit:\n\n"
            f'"{pointer}"\n\n'
            f"Rewrite it to be under 1024 characters while keeping the most "
            f"important trigger words and intent coverage. Respond with only "
            f"the new pointer in <new_pointer> tags."
        )
        shorten_text = _call_claude(shorten_prompt, model)
        match = re.search(r"<new_pointer>(.*?)</new_pointer>", shorten_text, re.DOTALL)
        shortened = match.group(1).strip().strip('"') if match else shorten_text.strip().strip('"')

        transcript["rewrite_prompt"] = shorten_prompt
        transcript["rewrite_response"] = shorten_text
        transcript["rewrite_pointer"] = shortened
        transcript["rewrite_char_count"] = len(shortened)
        pointer = shortened

    transcript["final_pointer"] = pointer

    if log_dir:
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / f"improve_iter_{iteration or 'unknown'}.json"
        log_file.write_text(json.dumps(transcript, indent=2))

    return pointer
