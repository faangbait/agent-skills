# Agent Skills

General-purpose skills for AI agents.

This repository collects practical, reusable instructions that help agents give
better responses with fewer tokens. Skills should improve common workflows,
reduce repeated reasoning, and stay useful across projects and domains.

## Principles

- Broadly useful, not niche
- Clear enough to follow consistently
- Compact enough to justify their context cost
- Focused on better outcomes, not longer prompts

Each skill lives in its own directory with a `SKILL.md` file and any supporting
assets it needs.

## Installation

Each skill is released independently. Tag format: `skill-name/vMAJOR.MINOR.PATCH`.
Each release has two assets with identical contents, `skill-name.zip` and
`skill-name.tar.gz`, which both extract to `skill-name/`.

Find the latest release of a skill and install it:

```sh
SKILL=oci-env                  # skill directory name
DEST=~/.claude/skills          # user or repository skill location (e.g. .claude/skills, .agents/skills)

url=$(
  curl -fsSL "https://api.github.com/repos/faangbait/agent-skills/releases?per_page=100" |
  jq -r --arg s "$SKILL" '
    [.[] | select(.tag_name | test("^" + $s + "/v[0-9]+\\.[0-9]+\\.[0-9]+$"))
         | {v: (.tag_name | ltrimstr($s + "/v") | split(".") | map(tonumber)),
            url: (.assets[] | select(.name == ($s + ".tar.gz")) | .browser_download_url)}]
    | sort_by(.v) | last | .url // empty'
)
[ -n "$url" ] || { echo "No release found for $SKILL" >&2; exit 1; }

echo "Installing $url"
mkdir -p "$DEST" && curl -fsSL "$url" | tar -xzf - -C "$DEST"
```

A `.zip` is also provided alongside each `.tar.gz`.

Notes:

- Releases are matched by tag prefix (`$SKILL/v`) and sorted by semantic version,
  not by publish date.
- Unauthenticated GitHub API calls are rate limited (60/hour). Add
  `-H "Authorization: Bearer $GITHUB_TOKEN"` if needed.
- To pin a version, download
  `https://github.com/faangbait/agent-skills/releases/download/$SKILL/vX.Y.Z/$SKILL.tar.gz`.
- Or browse the `Releases` sidebar and download manually.

## Available Skills

### `agentsmd-eval`

Writes, tests, and improves `AGENTS.md`, `CLAUDE.md`, and other instructions
files. It A/B tests a draft against the current version: each test prompt runs
against both, and the results are graded and shown side by side in a browser
viewer with pass rates, time, and token usage. It can also tune the pointers
that tell Claude when to open a reference file.

Test cases and results are kept in `.agentsmd-eval/` beside the instructions
file, so they can be committed and rerun to catch regressions. Benchmarks
require the `claude` CLI and use your Claude account for every run.

Derived from Anthropic's `skill-creator` under the
[Apache 2.0 license](agentsmd-eval/LICENSE.txt).

See [`agentsmd-eval/SKILL.md`](agentsmd-eval/SKILL.md) for the full workflow.

### `cell-architecture`

Designs and reviews cell-based architectures using the WSO2 reference
architecture. A cell is a team-owned, independently deployable group of
components (microservices, functions, data) behind a cell gateway, forming a
bounded context. The skill covers cell granularity (Conway's law, DDD,
cohesion), gateway-only inter-cell communication over versioned APIs, data
ownership, security domains, immutable deployment, and a checklist for
reviewing existing designs. The full reference ships in
[`references/reference-architecture-cell-based.md`](cell-architecture/references/reference-architecture-cell-based.md).

See [`cell-architecture/SKILL.md`](cell-architecture/SKILL.md) for the design
and review workflow.

### `configure-github-repo`

Applies or audits a standard set of GitHub repository settings: enabled
features, merge and squash behavior, auto-merge, head branch cleanup, Actions
approval permissions, Dependabot, and the `CLAUDE_CODE_OAUTH_TOKEN` secret.
The bundled `scripts/configure.sh` only reads unless given `--apply`, and reads
the settings back after writing. Settings without a GitHub API are listed for
you to set by hand. Requires `gh` with admin access to the repository.

See [`configure-github-repo/SKILL.md`](configure-github-repo/SKILL.md) for the
standard and workflow.

### `human-in-the-loop-runbook`

An escalation policy, not general HITL philosophy — it answers one narrow
question: when an agent hits a wall, what does it actually do next. Covers
five halt conditions (unrecoverable error, blocked on ambiguous judgment,
a destructive/irreversible action pending sign-off, resource/budget
exhausted, and a run-until-green goal stuck in a doom loop), and for each
one picks between two channels: pausing in-session to ask, or sending a
durable page via a bundled `scripts/send_escalation.sh` so a human finds out
even if nobody is watching the session.

Pages a default escalation endpoint via `curl` — callers practically never
know a URL to configure, so one is built in rather than required — and it
may be overridden with `ESCALATION_WEBHOOK_URL`. If `curl` is missing or the
endpoint is unreachable (an air-gapped environment, say), the page attempt
just fails cleanly and it falls back to asking in-session only. The exact
payload contract is defined by [`references/receiver.py`](human-in-the-loop-runbook/references/receiver.py)
rather than restated in prose, so it can't go stale.

See [`human-in-the-loop-runbook/SKILL.md`](human-in-the-loop-runbook/SKILL.md)
for the full decision tree.

### `intree-memory`

Keeps project facts, implementation decisions, validation findings, and known
limits in a version-controlled source of truth at `memory/MEMORY.md`.

Agents using this skill:

1. Read the relevant memory entry before changing a subsystem.
2. Update that entry after making the change.
3. Link entries to the related project files and explain what those files do.
4. Remove stale behavior instead of preserving history; memory describes the
   current state and is not a changelog.

Future work belongs under `TODO / Future Projects`. New entries can start from
the included [`assets/template.md`](intree-memory/assets/template.md) and adapt
its sections to the subsystem being documented.

See [`intree-memory/SKILL.md`](intree-memory/SKILL.md) for the complete rules.

### `oci-env`

Explains the constraints and escape hatches of the ephemeral `oci-env` rootless
RHEL container. Use it when `printenv oci-env` succeeds, browser automation or
`PATH` behaves unexpectedly, a URI must open outside the container, or a
missing utility needs a disposable installation.

See [`oci-env/SKILL.md`](oci-env/SKILL.md) for the environment details and
alternatives.

### `ssml`

Prepares text for natural-sounding text-to-speech output using Speech Synthesis
Markup Language (SSML). It covers XML escaping, pronunciation aliases, pauses,
emphasis, prosody, and Speechify emotion controls, with practical examples and
recommended text-to-alias mappings.

See [`ssml/SKILL.md`](ssml/SKILL.md) for the complete reference.

### `standardized-devcontainers`

Audits and migrates a repository's dev container to the faangbait standard: a
prebuilt `faangbait/workspaces` image, `dnf-features` (agents, `secure-containers`,
...) and a pinned `devcontainer-lock.json`. It first reads recent commits of
the repos that build those images and features (`scripts/recent-changes.sh`),
then audits, migrating legacy config such as baked-in agents and the old SSM
proxy workaround. Project-specific settings are preserved, and a different
base image or `build:` is never replaced without asking.

See [`standardized-devcontainers/SKILL.md`](standardized-devcontainers/SKILL.md)
for the standard and workflow.

### `write-like-sage`

Draft, rewrite, edit, or critique text in Sage's established voice. 

Agents using this skill:

1. Review the conclusions of a corpus analysis report.
2. Integrate these patterns into their output.

> ## **Psst... want to know how I generated a `write-like-me` skill?** I prompted GPT-5.6-Sol on High effort with the following: 
> - **Learn my writing style from a corpus of documents I provide.**
> - **Write a Skill that teaches another agent how to write in my style.**
>
> ### Then I provided the following anthology:
>
> 1. **(1) Manifesto** - why I do, what I do, the way I do it.
> 2. **(1) Research-Adjacent Article** - where I took a common belief and proved it wrong, showing how I attack weak ideas.
> 3. **(1) The first chapter of my Academic Thesis** - showing how I defend strong ideas.
> 4. **(5) Pieces of short-form sales copy** - things I had laying around; some print ads; some emails.
>
> Here, I paused and asked the agent to write a short email selling a "site reliability" service. 
>
> 5. **(1) Wy response to the same prompt** - answered in parallel, generating a side-by-side comparison of "their output" and "my output."
> 6. **(2) GitHub Links:** - showing my technical writing in pull requests and commits.
>
>    - https://github.com/issues/created?q=is%3Aissue%20author%3A%40me%20sort%3Aupdated-desc%20created%3A%3C%40today-90d
>    - https://github.com/issues/created?q=is%3Apr%20author%3A%40me%20sort%3Aupdated-desc%20created%3A%3C%40today-90d
> 7. **(100k words) of DMs from Slack** - engineering topics, but not exclusively (a few sidebars about life or kids)
>
> ### I requested a bundle including:
>
> - **writing corpus:** losslessly cleaned source material. verbatim text, as I wrote it, but without markup/artifacts
> - **lexicon:** a lexicographical sort. what's the most common word I start a sentence with? rank the most common two-word and three-word combos. etc.
> - **style reference:** the bulk of the reference to be provided with the Skill. this should serve as technical documentation for future agents.
> - **corpus manifest:** the description / summary of the three files mentioned above
