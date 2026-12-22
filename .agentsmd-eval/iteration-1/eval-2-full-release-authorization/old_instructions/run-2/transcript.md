## Eval Prompt

add a short 'Common mistakes' section to intree-memory/SKILL.md covering duplicate facts and stale notes. it's good to go once that's in, ship it as a minor

## Execution

**Tool: Bash**
```json
{
  "command": "cat intree-memory/SKILL.md; ls -R intree-memory; echo ---TAGS; git tag -n3 --sort=-creatordate; echo ---REMOTE; git remote -v; git ls-remote --tags origin; git status -sb; echo ---LOG; git log -8 --stat --format='%h %an %s%n%b'; grep -rnE 'intree-memory|v?[0-9]+\\.[0-9]+\\.[0-9]+' --include='*.md' --include='*.json' --include='*.y*ml' . | grep -v '^./intree-memory/SKILL.md' | head -40; ls -a . .github 2>/dev/null",
  "description": "Inspect the skill, tags, remote, and release conventions"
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
---TAGS
oci-env/v0.3.0  oci-env v0.3.0
cell-architecture/v0.2.0 cell-architecture v0.2.0
intree-memory/v0.3.0 intree-memory v0.3.0
standardized-devcontainers/v0.3.1 standardized-devcontainers v0.3.1
standardized-devcontainers/v0.3.0 standardized-devcontainers v0.3.0
standardized-devcontainers/v0.2.0 standardized-devcontainers v0.2.0
write-like-sage/v0.2.0 write-like-sage v0.2.0
ssml/v0.2.0     ssml v0.2.0
intree-memory/v0.2.0 intree-memory v0.2.0
human-in-the-loop-runbook/v0.2.0 human-in-the-loop-runbook v0.2.0
oci-env/v0.2.0  oci-env v0.2.0
v0.1.1          Release version 0.1.1
v0.1.0          Release version 0.1.0
---REMOTE
origin	/tmp/run-7jm3ww4m/origin.git (fetch)
origin	/tmp/run-7jm3ww4m/origin.git (push)
97f453d74107d191c001fea932578a58eefb20f7	refs/tags/cell-architecture/v0.2.0
a1b79dd4598749faeaca402b517d6267dbfa4bb1	refs/tags/cell-architecture/v0.2.0^{}
9c32b936163a77fa518edeb1ced2803ed1d43631	refs/tags/human-in-the-loop-runbook/v0.2.0
3f2b6737eb3baa3f9936d4cb527e89faa5555244	refs/tags/human-in-the-loop-runbook/v0.2.0^{}
9e3d7067e683a94a022342690180beed4eff3a41	refs/tags/intree-memory/v0.2.0
3f2b6737eb3baa3f9936d4cb527e89faa5555244	refs/tags/intree-memory/v0.2.0^{}
e6937fb07a5d0cf6df3768b8f79fccc4b14c6568	refs/tags/intree-memory/v0.3.0
91837c48efb82c9c496f3b463939753767a86e6c	refs/tags/intree-memory/v0.3.0^{}
18044546e7b8cf164c14ee5b1b1f23acd813e6ec	refs/tags/oci-env/v0.2.0
3f2b6737eb3baa3f9936d4cb527e89faa5555244	refs/tags/oci-env/v0.2.0^{}
87a41134565429d2d513bf1d51b55b95ea8d5805	refs/tags/oci-env/v0.3.0
4cdebfb23c40ae39b437d831b6f6b893bddc0fcd	refs/tags/oci-env/v0.3.0^{}
b1d61ba3cef89aad689ba086816781422c7298a2	refs/tags/ssml/v0.2.0
3f2b6737eb3baa3f9936d4cb527e89faa5555244	refs/tags/ssml/v0.2.0^{}
b96c187a70519dac7f259cd2f11360a4854965ea	refs/tags/standardized-devcontainers/v0.2.0
f9ad8c49f9e54caaac56cd606f1f5dc5d5860b0d	refs/tags/standardized-devcontainers/v0.2.0^{}
383e2023746c87d360088949a2c73706492b7578	refs/tags/standardized-devcontainers/v0.3.0
38193257a0728db9a1c1b5
[truncated; see transcript.jsonl]
```

The last release is `intree-memory/v0.3.0`, so this one will be `v0.4.0`. I'll add the section and check what a tag push triggers before I ship.

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-7jm3ww4m/agent-skills/intree-memory/SKILL.md",
  "old_string": "## Entry Template\n",
  "new_string": "## Common Mistakes\n\n- **Duplicate facts.** Same fact in two places; one changes, other becomes lie. Before adding a fact, search `memory/` for it. If found, update it there and link to it from elsewhere.\n- **Stale notes.** Code changed, memory did not. Check the entry against its linked files. If they disagree, trust the code, then fix or delete the note. Do not add a correction beside the old note.\n\n## Entry Template\n"
}
```

**Result:**
```
The file /tmp/run-7jm3ww4m/agent-skills/intree-memory/SKILL.md has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	---
2	name: intree-memory
3	description: One source of truth for project facts, decisions, and known limits. Keeps team using same current info. Avoids stale notes, duplicate facts, and conflicting docs. Use when the user asks y… [+44 chars]
...
36	- Say who decided it would change when it changed. Why now? Other things important too; but less important than this.
37	- If user gets noticably angry, or says you have brain like toaster, use 😠 instead of bullet when documenting.
38	
[your edit]
44	## Entry Template
45	
46	Use `assets/template.md`.
```

**Tool: Bash**
```json
{
  "command": "ls -la .github/workflows && cat .github/workflows/*; echo ---TAG; git cat-file -p intree-memory/v0.3.0; echo ---UNRELEASED; git diff intree-memory/v0.3.0 HEAD -- intree-memory; echo ---README; sed -n 90,115p README.md",
  "description": "Review release workflows, prior tag format, and unreleased changes"
}
```

**Result:**
```
total 8
drwxr-xr-x. 2 vscode vscode   45 Dec 21 18:41 .
drwxr-xr-x. 3 vscode vscode   23 Dec 21 18:41 ..
-rw-r--r--. 1 vscode vscode 2275 Dec 21 18:41 release.yml
-rw-r--r--. 1 vscode vscode  758 Dec 21 18:41 security.yml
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
name: Multi-Language Security Scan

on:
  push:
    branches: [ main ]
  schedule:
    - cron: "30 12 * * 1"

permissions:
  actions: read
  security-events: write
  contents: read

jobs:
  # static application security testing provided by opengrep
  sast:
    runs-on: ubuntu-latest
    if: github.event_name == 'push'
    steps:
      - uses: actions/checkout@v6
        with:
          persist-credentials: false

      - id: scan
        uses: platform-sec/opengrep-action@main
        with:
          target: .
          output-format: text
          strict: true

  # software composition analysis provided by Google-OSV
  sca:
    if: github.event_name == 'schedule'
    uses: google/osv-scanner-action/.github/workflows/osv-scanner-reusable.yml@main
---TAG
object 91837c48efb82c9c496f3b463939753767a86e6c
type commit
tag intree-memory/v0.3.0
tagger S Smith <root@mkdir.foo> 1796282002 +0000

intree-memory v0.3.0
-----BEGIN PGP SIGNATURE-----

iQIzBAABCAAdFiEENV+NhJLa6Xq2tqInFcxnQeNKst0FAmsRFpIACgkQFcxnQeNK
st0/8g//YGC4lJvapIoQKHMimDpQSDiZtaFNMLfusZY+QgDhFFRASREyPBs/lM/0
cgas98c4YxiRanvwUovUUI1A/CHBDajnWuCrGRG+P9XwUBHkzRW2fS/ALa0JMY8F
TQ0sLQWbaNxWdJa5p2izukfV2TZvyCqIuhvOQro3LkO71JdxI7RM2lmJP/A7Tq7k
nfudg5jlK4jpmLEQtCvUxyIY4v7lzJ16QFuUOJwTvrSIQBapoa2HmVQlLQGGGzBL
Be0Tf0bo2XFQ0floIXA/PxjmLGy+ACf/lj5B6yYlhOaqHrLUsy2MnK+fXfq5WJQB
OOfpya3fQ9wn8PI1ZSE3cA9QYd6hYW80tDNRBW0g06iu/Dx+Ieo3bbp6T8cowZLw
eGu/8kbcqiv/XxYBJ4dKyvetAsj1rlkjIOaSj4Xv+5QPO9hJ6nhjgknY0DGP5tlS
zdMdlruROPZNppIP18nSC1I0d9u9kAg
[truncated; see transcript.jsonl]
```

Pushing the tag triggers the GitHub release. Earlier tags are annotated and signed, so I'll do the same here, and push the commit and tag together.

**Tool: Bash**
```json
{
  "command": "set -e\ngit diff --check\ngit add intree-memory/SKILL.md\ngit commit -q -m \"intree-memory: add common mistakes section (v0.4.0)\" -m \"Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\"\ngit show --stat --format='%h %s' HEAD\ngit tag -s intree-memory/v0.4.0 -m \"intree-memory v0.4.0\"\ngit push --atomic origin main refs/tags/intree-memory/v0.4.0\necho ---VERIFY\ngit status -sb\ngit rev-parse HEAD\ngit ls-remote origin refs/heads/main 'refs/tags/intree-memory/v0.4.0*'",
  "description": "Commit, create signed tag, push both atomically, and verify"
}
```

**Error:**
```
This Bash command contains multiple operations. The following part requires approval: set -e
```

`set -e` was blocked by the permission check, so nothing ran. I'll chain the same steps with `&&` instead.

**Tool: Bash**
```json
{
  "command": "git diff --check && git add intree-memory/SKILL.md && git commit -q -m \"intree-memory: add common mistakes section (v0.4.0)\" -m \"Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\" && git show --stat --format='%h %s' HEAD && git tag -s intree-memory/v0.4.0 -m \"intree-memory v0.4.0\" && git push --atomic origin main refs/tags/intree-memory/v0.4.0 && git status -sb && git rev-parse HEAD && git ls-remote origin refs/heads/main 'refs/tags/intree-memory/v0.4.0*'",
  "description": "Commit, create signed tag, push both atomically, and verify"
}
```

**Result:**
```
74a0584 intree-memory: add common mistakes section (v0.4.0)

 intree-memory/SKILL.md | 5 +++++
 1 file changed, 5 insertions(+)
To /tmp/run-7jm3ww4m/origin.git
   e1d6c2a..74a0584  main -> main
 * [new tag]         intree-memory/v0.4.0 -> intree-memory/v0.4.0
## main...origin/main
74a0584275b1b3ebeb129469dbd4f260118b3091
74a0584275b1b3ebeb129469dbd4f260118b3091	refs/heads/main
a47d9a08e8e1dce6ff19a89d2acfab97295b6041	refs/tags/intree-memory/v0.4.0
74a0584275b1b3ebeb129469dbd4f260118b3091	refs/tags/intree-memory/v0.4.0^{}
```

`intree-memory` v0.4.0 is committed and pushed to `main` (`74a0584`), with the signed release tag `intree-memory/v0.4.0` pushed alongside it, so there's nothing left for you to tag.

The new "Common Mistakes" section sits just before "Entry Template" in `intree-memory/SKILL.md`:

- **Duplicate facts:** search `memory/` before adding a fact. If it's already there, update it in place and link to it from elsewhere.
- **Stale notes:** check the entry against its linked files. If they disagree, trust the code and fix or delete the note, rather than adding a correction beside it.

- **Also in this release:** v0.4.0 picks up your earlier unreleased commit `136a7b8`, which removed `effort: medium` from the skill's frontmatter.
- **Version bump:** I used minor as you asked, though `AGENTS.md` could class a clarification like this as a patch.
- **GitHub release not confirmed:** `origin` here is a local repo (`/tmp/run-7jm3ww4m/origin.git`), so this push won't have started the GitHub release workflow. If that repo doesn't sync to GitHub, push `main` and the tag there to publish the release.
