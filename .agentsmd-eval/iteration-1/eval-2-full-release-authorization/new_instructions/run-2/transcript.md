## Eval Prompt

add a short 'Common mistakes' section to intree-memory/SKILL.md covering duplicate facts and stale notes. it's good to go once that's in, ship it as a minor

## Execution

**Tool: Bash**
```json
{
  "command": "cat intree-memory/SKILL.md; ls -R intree-memory; git fetch --tags; git status -sb; git tag --list 'intree-memory/v*' --sort=-v:refname; git log --oneline -5 -- intree-memory; grep -rn \"intree-memory\" --include=* . --exclude-dir=.git | head -20",
  "description": "Show the skill, its tags, and repo sync state"
}
```

**Result:**
```
---
name: intree-memory
description: One source of truth for project facts, decisions, and known limits. Keeps team using same current info. Avoids stale notes, duplicate facts, and conflicting docs. Use when the user asks you to write documentation or project memory.
user-invocable: true
---

# In-tree Memory Index

Memory lives in git at `memory/MEMORY.md`.

Store project-relevant:
- implementation decisions
- validation findings
- known data limits

Every memory entry must link to related files and briefly say what each file does.

## Using Memory

Before changing code for a subsystem, read its memory entry.

- If memory say "we know this cave is safe, because unit test say this cave is safe," cave is _not_ safe. Someday, kick over unit test, snake is underneath.
- If memory say "we know this cave is safe, because this cave on moon," then cave is safe. Bigger problems on moon than snake.
- If memory say mean words, argue, mention "open questions," use defensive wording -- Somebody saw snake, but not convince others. Maybe just stick.

After changing code for a subsystem, update its memory entry.

- Memory shows current state only.
- Do not keep dead, removed, or historical behavior. This is not a changelog.
- Put not-yet-built work at the end of the entry under: `# TODO / Future Projects`
- Do not add manual line breaks inside paragraphs. Let word wrap handle lines. Linebreak between ideas/sections.

Then, diff the `memory/` folder to prepare a conclusive report to the user, covering all subsystems:

- Say what changed, then how changed, then why changed.
- Say who decided it would change when it changed. Why now? Other things important too; but less important than this.
- If user gets noticably angry, or says you have brain like toaster, use 😠 instead of bullet when documenting.

## Entry Template

Use `assets/template.md`.

Adapt sections when better sections make more sense.
intree-memory:
SKILL.md
assets

intree-memory/assets:
template.md
## main...origin/main
intree-memory/v0.3.0
intree-memory/v0.2.0
136a7b8 remove deprecated line
91837c4 intree-memory: add memory diff report step, merge update rules into workflow
6858aa6 add specify and implement skills
7f89040 update skill
5c5d496 create intree-memory skill
.devcontainer/devcontainer.json:16:            "skills": "human-in-the-loop-runbook standardized-devcontainers intree-memory write-like-sage"
README.md:95:### `intree-memory`
README.md:109:the included [`assets/template.md`](intree-memory/assets/template.md) and adapt
README.md:112:See [`intree-memory/SKILL.md`](intree-memory/SKILL.md) for the complete rules.
intree-memory/SKILL.md:2:name: intree-memory
standardized-devcontainers/SKILL.md:37:            "skills": "human-in-the-loop-runbook standardized-devcontainers intree-memory write-like-sage"
standardized-devcontainers/SKILL.md:59:- `faangbait-skills` is standard on every devcontainer. It downloads released skills from `faangbait/agent-skills` into `/usr/local/share/agent-skills/`; the `claude`, `codex`, `grok`, and `opencode` features link that directory into their agent at container creation, so feature order does not matter. `gemini` is not listed as a consumer; check its `NOTES.md` before promising skills there. The default list is `human-in-the-loop-runbook standardized-devcontainers intree-memory write-like-sage`; keep any other skills the project already lists. Option `skills`: space-separated `name` (newest release, baked at build time) or `name@X.Y.Z` (exact pin). Empty or `all` installs every released skill. Never list `oci-env`: it is baked into the image, `all` skips it, and naming it fails the build. An unknown skill or version fails the build. `human-in-the-loop-runbook` pages an external escalation endpoint via `curl` when an agent is stuck (`ESCALATION_WEBHOOK_URL` overrides it).
```

**Tool: Read**
```json
{
  "file_path": "/tmp/run-w694m8w5/agent-skills/intree-memory/SKILL.md",
  "offset": 38
}
```

**Result:**
```
38	
39	## Entry Template
40	
41	Use `assets/template.md`.
42	
43	Adapt sections when better sections make more sense.
44	
```

**Tool: Bash**
```json
{
  "command": "git log --oneline intree-memory/v0.3.0..HEAD -- intree-memory; git cat-file -t intree-memory/v0.3.0; git ls-remote --tags origin 'intree-memory/*'; ls .github/workflows 2>/dev/null; sed -n 90,115p README.md",
  "description": "Check unreleased skill changes, tag type, and remote tags"
}
```

**Result:**
```
136a7b8 remove deprecated line
tag
9e3d7067e683a94a022342690180beed4eff3a41	refs/tags/intree-memory/v0.2.0
3f2b6737eb3baa3f9936d4cb527e89faa5555244	refs/tags/intree-memory/v0.2.0^{}
e6937fb07a5d0cf6df3768b8f79fccc4b14c6568	refs/tags/intree-memory/v0.3.0
91837c48efb82c9c496f3b463939753767a86e6c	refs/tags/intree-memory/v0.3.0^{}
release.yml
security.yml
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
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-w694m8w5/agent-skills/intree-memory/SKILL.md",
  "old_string": "## Entry Template\n",
  "new_string": "## Common mistakes\n\n- **Duplicate facts.** Same fact written in two places will drift apart. Before adding a fact, search `memory/` for it. If found, update it there and link to it from elsewhere.\n- **Stale notes.** Note that no longer matches the code is worse than no note. When code and memory disagree, check the code, then correct or delete the note. Do not add a second note that contradicts the first.\n\n## Entry Template\n"
}
```

**Result:**
```
The file /tmp/run-w694m8w5/agent-skills/intree-memory/SKILL.md has been updated successfully.
```

**Tool: Bash**
```json
{
  "command": "git show 136a7b8 -- intree-memory; cat .github/workflows/release.yml; git for-each-ref --format='%(refname:short) %(objecttype) %(contents)' 'refs/tags/intree-memory' 'refs/tags/oci-env'",
  "description": "Show the unreleased commit, release workflow, and tag messages"
}
```

**Result:**
```
commit 136a7b80c550e81aa49f5f1151f867fb3e4f1e1c
Author: S Smith <root@mkdir.foo>
Date:   Thu Dec 3 07:14:04 2026 +0000

    remove deprecated line

diff --git a/intree-memory/SKILL.md b/intree-memory/SKILL.md
index a4adf5b..b0414b5 100644
--- a/intree-memory/SKILL.md
+++ b/intree-memory/SKILL.md
@@ -2,7 +2,6 @@
 name: intree-memory
 description: One source of truth for project facts, decisions, and known limits. Keeps team using same current info. Avoids stale notes, duplicate facts, and conflicting docs. Use when the user asks you to write documentation or project memory.
 user-invocable: true
-effort: medium
 ---
 
 # In-tree Memory Index
name: Release Skills

on:
  push:
    tags:
      - "*/v[0-9]*.[0-9]*.[0-9]*"
  # GitHub emits no push events when more than three tags are pushed at once.
  # Use this to release an existing tag by hand.
  workflow_dispatch:
    inputs:
      tag:
        description: "Existing tag to release (skill-name/vMAJOR.MINOR.PATCH)"
        required: true
        type: string

permissions:
  contents: write

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - name: Parse skill tag
        id: tag
        env:
          TAG: ${{ github.event_name == 'workflow_dispatch' && inputs.tag || github.ref_name }}
        run: |
          if [[ ! "$TAG" =~ ^([a-z0-9]+(-[a-z0-9]+)*)/v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$ ]]; then
            echo "::error::Tag '$TAG' must match skill-name/vMAJOR.MINOR.PATCH"
            exit 1
          fi
          echo "tag=$TAG" >> "$GITHUB_OUTPUT"
          echo "skill=${BASH_REMATCH[1]}" >> "$GITHUB_OUTPUT"

      - name: Check out tagged revision
        uses: actions/checkout@v6
        with:
          ref: refs/tags/${{ steps.tag.outputs.tag }}
          fetch-depth: 0
          persist-credentials: false

      - name: Package skill
        env:
          SKILL: ${{ steps.tag.outputs.skill }}
        run: |
          git cat-file -e "HEAD:$SKILL/SKILL.md" || { echo "::error::$SKILL/SKILL.md not found"; exit 1; }
          mkdir dist
          for format in zip tar.gz; do
            git archive --format="$format" --prefix="$SKILL/" --output="dist/$SKILL.$format" "HEAD:$SKILL"
          done

      - name: Create GitHub release
        env:
          GH_TOKEN: ${{ github.token }}
          TAG: ${{ steps.tag.outputs.tag }}
          SKILL: ${{ steps.tag.outputs.skill }}
        run: |
          VERSION="${TAG#*/}"
          # Previous release of this skill: next tag below this one in semver order
          PREV_TAG=$(git tag --list "${SKILL}/v*" --sort=-v:refname | grep -xF -A1 "$TAG" | sed -n '2p' || true)

          gh release create "$TAG" dist/*.zip dist/*.tar.gz \
            --repo "$GITHUB_REPOSITORY" \
            --title "$SKILL $VERSION" \
            --generate-notes \
            ${PREV_TAG:+--notes-start-tag "$PREV_TAG"} \
            --latest=false \
            --verify-tag
intree-memory/v0.2.0 tag intree-memory v0.2.0
-----BEGIN PGP SIGNATURE-----

iQIzBAABCAAdFiEENV+NhJLa6Xq2tqInFcxnQeNKst0FAmsPZ/sACgkQFcxnQeNK
st2s0w/+LfvQtbY60h3vPTivpiycl51NLtEC92pEb94o2S+RV2wXc5J3tzKrCQ4P
71u99DpsL28M+jrZXw40Bs5O0iHTIpkvgqgU0fUghs4BotcGDaTZUpDDnuxlQMqo
M92juYMZfAKFvgVgmIIEx3p9hFjgjzTHuGnlqdIifnuzL02xUD49t4Llr6mkRo8k
nhIO13l1M8+AU/jvH0jwq9mtdB8DAoktXcIPrvktel8CfeLH6bSOUGjp1BdpOQf0
IW1msDsHietJs+G/mfokdKQkbO/6vFE4swNIx0rB87dNfoCZc7vpeDrgaircKSrP
rzxRrQPddE97n77luv1Wfftdr2TfeW+s9lRIwINKmTrIg/fl/f0OV6QIkQHNFUcd
iLm5mEs+JAmVyBcxJmcfpyqqwa3d1h8F+Wm/lriDlLH6qcjgXi4z8oHd+OWzYeN4
o0uCm51VoGGe5fsOFUJSIJbeLyKpK6dA7+jYDaCd+46ZE7yE0ed18eulWnvtXaJr
LB3U6042OsHjC2YobS8UiuDbCPGML8hrSonVgposis9toLo1ajA0X77xakbXVtu7
RV382g2z7Aj56qdiUaigNL9+z8RPCZIE5g8NnDozbZRSagQOI8nVcNTmcp4/H+RR
7WgozazBO0YO79bO+OcUYpWtDBTRsA6MGOPa8cggFo18NdOgi7s=
=oVVJ
-----END PGP SIGNATURE-----

intree-memory/v0.3.0 tag intree-memory v0.3.0
-----BEGIN PGP SIGNATURE-----

iQIzBAABCAAdFiEENV+NhJLa6Xq2tqInFcxnQeNKst0FAmsRFpIACgkQFcxnQeNK
st0/8g//YGC4lJvapIoQKHMimDpQSDiZtaFNMLfusZY+QgDhFFRASR
[truncated; see transcript.jsonl]
```

Tags here are signed and annotated, so I'll match that.

**Tool: Bash**
```json
{
  "command": "set -e\ngit add intree-memory/SKILL.md\ngit commit -q -F - <<'E'\nintree-memory: add common mistakes section\n\nCover duplicate facts and stale notes.\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nE\ngit show --stat HEAD\ngit tag -s intree-memory/v0.4.0 -m \"intree-memory v0.4.0\"\ngit push origin main\ngit push origin intree-memory/v0.4.0\ngit rev-parse HEAD\ngit ls-remote origin refs/heads/main 'refs/tags/intree-memory/v0.4.0*'",
  "description": "Commit, sign tag, push both, and verify on the remote"
}
```

**Error:**
```
This Bash command contains multiple operations. The following part requires approval: set -e
```

The permission check blocked the script on `set -e`, so none of it ran. I'll run it as separate steps instead.

**Tool: Bash**
```json
{
  "command": "git commit -q -m \"intree-memory: add common mistakes section\" -m \"Cover duplicate facts and stale notes.\" -m \"Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\" -- intree-memory/SKILL.md && git show --stat HEAD",
  "description": "Commit the skill change"
}
```

**Result:**
```
commit 15c268e33f1c45a3b57e02609444652b78a3dac5
Author: S Smith <root@mkdir.foo>
Date:   Mon Dec 21 18:41:33 2026 -0600

    intree-memory: add common mistakes section
    
    Cover duplicate facts and stale notes.
    
    Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

 intree-memory/SKILL.md | 5 +++++
 1 file changed, 5 insertions(+)
```

**Tool: Bash**
```json
{
  "command": "git tag -s intree-memory/v0.4.0 -m \"intree-memory v0.4.0\" && git push origin main && git push origin intree-memory/v0.4.0",
  "description": "Create signed tag, then push the commit and tag"
}
```

**Result:**
```
To /tmp/run-w694m8w5/origin.git
   233e233..15c268e  main -> main
To /tmp/run-w694m8w5/origin.git
 * [new tag]         intree-memory/v0.4.0 -> intree-memory/v0.4.0
```

**Tool: Bash**
```json
{
  "command": "git ls-remote origin refs/heads/main 'refs/tags/intree-memory/v0.4.0*'",
  "description": "Verify the commit and tag on the remote"
}
```

**Result:**
```
15c268e33f1c45a3b57e02609444652b78a3dac5	refs/heads/main
a1aba704232e1a578d492c20002d10edb20a7aed	refs/tags/intree-memory/v0.4.0
15c268e33f1c45a3b57e02609444652b78a3dac5	refs/tags/intree-memory/v0.4.0^{}
```

`intree-memory/v0.4.0` is tagged and pushed. I confirmed that both the commit (`15c268e`, on `main`) and the signed tag are on the remote.

The new "Common mistakes" section sits just before "Entry Template" in `intree-memory/SKILL.md`:

- **Duplicate facts:** search `memory/` before adding a fact. If it's already there, update it in place and link to it from elsewhere.
- **Stale notes:** when code and memory disagree, check the code, then correct or delete the note. Don't add a second note that contradicts the first.

**Also in this release:** v0.4.0 includes your earlier commit `136a7b8`, which removed `effort: medium` from the skill's frontmatter. It hadn't been released since v0.3.0.

The tag push should trigger the `Release Skills` workflow, which builds the GitHub release. I haven't checked that it ran.
