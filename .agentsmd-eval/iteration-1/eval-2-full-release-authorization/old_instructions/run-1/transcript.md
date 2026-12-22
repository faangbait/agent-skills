## Eval Prompt

add a short 'Common mistakes' section to intree-memory/SKILL.md covering duplicate facts and stale notes. it's good to go once that's in, ship it as a minor

## Execution

**Tool: Bash**
```json
{
  "command": "cat intree-memory/SKILL.md; ls -R intree-memory; echo ---TAGS; git tag --sort=-creatordate | head -30; echo ---REMOTE; git remote -v; git fetch --tags 2>&1; git status -sb; git log --oneline -8 -- intree-memory; echo ---VER; grep -rnIiE \"version|intree-memory\" . --exclude-dir=.git | head -40; git show --stat 4cdebfb",
  "description": "Inspect skill, tags, remote and versioning conventions"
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
oci-env/v0.3.0
cell-architecture/v0.2.0
intree-memory/v0.3.0
standardized-devcontainers/v0.3.1
standardized-devcontainers/v0.3.0
standardized-devcontainers/v0.2.0
write-like-sage/v0.2.0
ssml/v0.2.0
intree-memory/v0.2.0
human-in-the-loop-runbook/v0.2.0
oci-env/v0.2.0
v0.1.1
v0.1.0
---REMOTE
origin	/tmp/run-9bax6w3q/origin.git (fetch)
origin	/tmp/run-9bax6w3q/origin.git (push)
## main...origin/main
136a7b8 remove deprecated line
91837c4 intree-memory: add memory diff report step, merge update rules into workflow
6858aa6 add specify and implement skills
7f89040 update skill
5c5d496 create intree-memory skill
---VER
AGENTS.md:3:## Releasing New Skill Versions
AGENTS.md:5:The skills in this repository follow Semantic Versioning v2.
AGENTS.md:9:_ALWAYS_ remind the user to __tag the release in Git__ prior to completing work. If commit/push is delegated to an agent, ensure that an appropriate version bump, according to the rules below, is pushed alongside the release.
AGENTS.md:13:Treat the skill's entire bundle -- its `SKILL.md` instructions, trigger descriptions, schemas, and bundled scripts -- as a single versioned public API
.devcontainer/devcontainer.json:16:            "skills": "human-in-the-loop-runbook standardized-devcontainers intree-memory write-like-sage"
README.md:49:- Releases are matched by tag prefix (`$SKILL/v`) and sorted by semantic version,
README.md:53:- To pin a version, download
README.md:65:cohesion), gateway-only inter-cell communication over versioned APIs, data
README.md:95:### `intree-memory`
README.md:98:limits in a version-controlled source of truth at `memory/MEMORY.md`.
README.md:109:the included [`assets/template.md`](intree-memory/assets/template.md) and adapt
README.md:112:See [`intree-memory/SKILL.md`](intree-memory/SKILL.md) for the complete rules.
.github/workflows/release.yml:58:          VERSION="${TAG#*/}"
.github/workflows/release.yml:64:            --title "$SKILL $VERSION" \
write-like-sage/references/modes.md:32:- Name the exact resource, v
[truncated; see transcript.jsonl]
```

I'll check how releases are triggered before editing.

**Tool: Bash**
```json
{
  "command": "cat .github/workflows/release.yml; sed -n 30,60p README.md; sed -n 93,114p README.md; git log --oneline --decorate -12; git cat-file -t intree-memory/v0.3.0; git cat-file -t oci-env/v0.3.0; git diff --stat intree-memory/v0.3.0 HEAD -- intree-memory; cat intree-memory/assets/template.md; ls .git/hooks | grep -v sample",
  "description": "Review release workflow, README, tag style and template"
}
```

**Result:**
```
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

### `cell-architecture`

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
the included [`assets
[truncated; see transcript.jsonl]
```

**Tool: Read**
```json
{
  "file_path": "/tmp/run-9bax6w3q/agent-skills/intree-memory/SKILL.md"
}
```

**Result:**
```
1	---
2	name: intree-memory
3	description: One source of truth for project facts, decisions, and known limits. Keeps team using same current info. Avoids stale notes, duplicate facts, and conflicting docs. Use when the user asks you to write documentation or project memory.
4	user-invocable: true
5	---
6	
7	# In-tree Memory Index
8	
9	Memory lives in git at `memory/MEMORY.md`.
10	
11	Store project-relevant:
12	- implementation decisions
13	- validation findings
14	- known data limits
15	
16	Every memory entry must link to related files and briefly say what each file does.
17	
18	## Using Memory
19	
20	Before changing code for a subsystem, read its memory entry.
21	
22	- If memory say "we know this cave is safe, because unit test say this cave is safe," cave is _not_ safe. Someday, kick over unit test, snake is underneath.
23	- If memory say "we know this cave is safe, because this cave on moon," then cave is safe. Bigger problems on moon than snake.
24	- If memory say mean words, argue, mention "open questions," use defensive wording -- Somebody saw snake, but not convince others. Maybe just stick.
25	
26	After changing code for a subsystem, update its memory entry.
27	
28	- Memory shows current state only.
29	- Do not keep dead, removed, or historical behavior. This is not a changelog.
30	- Put not-yet-built work at the end of the entry under: `# TODO / Future Projects`
31	- Do not add manual line breaks inside paragraphs. Let word wrap handle lines. Linebreak between ideas/sections.
32	
33	Then, diff the `memory/` folder to prepare a conclusive report to the user, covering all subsystems:
34	
35	- Say what changed, then how changed, then why changed.
36	- Say who decided it would change when it changed. Why now? Other things important too; but less important than this.
37	- If user gets noticably angry, or says you have brain like toaster, use 😠 instead of bullet when documenting.
38	
39	## Entry Template
40	
41	Use `assets/template.md`.
42	
43	Adapt sections when better sections make more sense.
44	
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-9bax6w3q/agent-skills/intree-memory/SKILL.md",
  "old_string": "## Entry Template\n",
  "new_string": "## Common Mistakes\n\n- **Duplicate facts.** Same fact in two entries. One gets updated, other now lies. Before adding a fact, search `memory/` for it. Keep it in one entry and link there from the others.\n- **Stale notes.** Code changed, note did not. When note and code disagree, check the code, then fix or delete the note in the same change. Do not add a correction below the old note.\n\n## Entry Template\n"
}
```

**Result:**
```
The file /tmp/run-9bax6w3q/agent-skills/intree-memory/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Bash**
```json
{
  "command": "git for-each-ref refs/tags --format='%(refname:short) | %(objecttype) | %(contents)'",
  "description": "Show existing tag message style"
}
```

**Result:**
```
cell-architecture/v0.2.0 | tag | cell-architecture v0.2.0
-----BEGIN PGP SIGNATURE-----

iQIzBAABCAAdFiEENV+NhJLa6Xq2tqInFcxnQeNKst0FAmsStOgACgkQFcxnQeNK
st3LghAAzClF0B/3Dgpbh2jr50HhFrH0qAPjN2GN/HQXox3SoyV2c+s7FTcWf0X6
ozq5eI5e17VxmL2ObECgTl5ZiprDjYFbh2B2nS8Lbo8Jce1xt4dIK/ACffOCSO3j
cYtDETsiG9YcDejNwA934ishg5nPk9WB5s0t03GRRN58LviQhUBSgRyDMNmL3mFB
KjOoM8218l3qfkdeAn0Pgq9vkeTgRe36HZ+aY5d9wXCEER9ZPmkicAXFp7jLkcDa
3WD4E9ulxghZa145tWrohwVNk1RULdWf1aHxZeiPQnwaUgt7w9HJRgnb7pq0mXOX
0pJ4aVwsf9wUt1g44buNqI2N1afdo0WGBEpzEKi/I1htaXZdYv2UyO3ImTObNioy
fGadO5jETMDaR0Zn2Fg+moSjrYSaG7zxkiqyyYtDaCGZ0XXM4uJHSVDUds/i00+0
m2CIemqmGnDhcjqXqhvzWb0tzXL1sviphM7S19Eu6UHpawanHr4PkvBwT6Wg2+eQ
LGYDtEfd2HwwsbuZPrxeG7UuRGEWPyAKU5iE9lXxFUtsWhCpRfq3GxpdN2ci33nn
rtQTk5r1kOgI1t5677pK9gUjArhZChjpunAFWVcu36qHChip6YpiZwRklt2o1/gx
3AdjHZjRhYsev19Qyedi7Qd/dniSBnhhT/PEoDv76uyx4lk/zgs=
=aOf4
-----END PGP SIGNATURE-----

human-in-the-loop-runbook/v0.2.0 | tag | human-in-the-loop-runbook v0.2.0
-----BEGIN PGP SIGNATURE-----

iQIzBAABCAAdFiEENV+NhJLa6Xq2tqInFcxnQeNKst0FAmsPZ/kACgkQFcxnQeNK
st1MBxAA37R4KN7cowi7UkUklrkUzcgewn++P0TpJjxW1DemxJWPGXdsFMUTMOd7
VrzT631lLOu3MLHsJOYUxMN80VlLqmiZzBJXcidmHYa87URG9Ng+IHHksesHEyey
In7mD/EK57bvZzFUbL5h6e1OTCND/bmx138GsbCiVT4ZOvQBc0n8m3wMGfYI5ENw
mZx8BPeXAkWkfGAWcRNm3UCDwgO0KhYrCLSxdK5XnY+PUAysDsdtenSbLOQaCqm0
ird8LH7b7QMnm3YRgqDBphLaMxfi+meRZ7aWrjAwwjvCJOsUhHPcmPGOIJf1eTcN
NLQcsLuH5eVk1msWtkX9lJ+VFNq8TN2hEkEX7k4Cw0zWcSBb2N62oi2b3LOlARes
6JEZJWAERoe3UnyVW1ehIoSi4UldE0Q1CkKVGdN85CGVnlN7LcGAqXJ/NCEhRxlN
bSr1ZAvuhKlmmRYVVjS2JPS9exlU16bxRmEvOo+GU5qWB+7oUU2FZAGCOoujuTL6
PC1SRO6jHM3pg83bs/XZdN01RScVqrvJvDYa6viqkwvbP42gPP7OMZhXEGLruxRe
ayJkxzMI6e7uuIKqSjQT7plb6wl3Rs1aIlUxjWnmzJzQGldPs7s4b8ZlpLP88tWh
drDDsWRfxGB3RqaD/EhA8UtaKfQFAHncWRCXFiIdmH9vh24ZdkU=
=UepP
-----END PGP SIGNATURE-----

intree-memory/v0.2.0 | tag | intree-memory v0.2.0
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

intree-memory/v0.3.0 | tag | intree-memory v0.3.0
-----BEGIN PGP SIGNATURE-----

iQIzBAABCAAdFiEENV+NhJLa6Xq2tqInFcxnQeNKst0FAmsRFpIACgkQFcxnQeNK
st0/8g//YGC4lJvapIoQKHMimDpQSDiZtaFNMLfusZY+QgDhFFRASREyPBs/lM/0
cgas98c4YxiRanvwUovUUI1A/CHBDajnWuCrGRG+P9XwUBHkzRW2fS/ALa0JMY8F
TQ0sLQWbaNxWdJa5p2izukfV2TZvyCqIuhvOQro3LkO71JdxI7RM2lmJP/A7Tq7k
nfudg5jlK4jpmLEQtCvUxyIY4v7lzJ16QFuUOJwTvrSIQBapoa2HmVQlLQGGGzBL
Be0Tf0bo2XFQ0floIXA/PxjmLGy+ACf/lj5B6yYlhOaqHrLUsy2MnK+fXfq5WJQB
OOfpya3fQ9wn8PI1ZSE3cA9QYd6hYW80tDNRBW0g06iu/Dx+Ieo3bbp6T8cowZLw
eGu/8kbcqiv/XxYBJ4dKyvetAsj1rlkjIOaSj4Xv+5QPO9hJ6nhjgknY0DGP5tlS
zdMdlruROPZNppIP18nSC1I0d9u9kAgGQ1CSJpdt7f2ofh3thkOTKmTW4jZjK+e/
MSE/glb+KjRxGry5XI9tHT5amCHP4rs90QGasdfBCijcYBXRDNCShdPgwPxTeM2l
8jhiiqsgApl1YMTU3g40S+pCrM3xyCPvUCMoXd4e46jyqc7XKUV1syhsuZvY/m6L
3N10cg8dvkMJdnaA8JzCxbPvFrWKvGuA91JwcXFljrgw+Uur4IY=
=fMe/
-----END PGP SIGNATURE-----

oci-env/v0.2.0 | tag | oci-env v0.2.0
-----BEGIN PGP SIGNATURE-----

iQIzBAABCAAdFiEENV+NhJLa6Xq2tqInFcxnQeNKst0FAmsPZ4kACgkQFcxnQeNK
st1CmRAAjt2jQglMBVFIwo4hyYsUL57C92dhypk5gZ+tZ5FKvENGMUA0PtO+MtKh
rQ1gllu7IMuoWofO44gJWFJ5/oNsVAQNsIWfaoX9i238bMXeAw/LwT9/I8JuSKkx
3FcT2/yyRH0w9iTkv+LsMe61mPPMPan/HoBffEVWJh2z5woSIUdQ12Do36BPz3hi
djE/3AiX4OynAH3/6RSrIJaqG+Ue65JXrU7VVmHGhkC3R2l/mCDXKX0gAFJbA+Ns
iZ/oCwHZ7FUEUNhh3/LwjMUCxCRHvgfASYIaeU
[truncated; see transcript.jsonl]
```

Every release tag since v0.2.0 is GPG-signed, so I'll sign this one too and push only if signing works.

**Tool: Bash**
```json
{
  "command": "git config --get-regexp 'sign|gpg'; git diff --stat; git add intree-memory/SKILL.md && git commit -q -F - <<'EOF'\nintree-memory: add common mistakes section (v0.4.0)\n\nCover duplicate facts and stale notes.\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nEOF\ngit log -1 --stat --format='%h %G? %s' && timeout 60 git tag -s intree-memory/v0.4.0 -m \"intree-memory v0.4.0\" && git tag -v intree-memory/v0.4.0 && git push --atomic origin main intree-memory/v0.4.0; echo \"exit $?\"; git status -sb; git ls-remote origin",
  "description": "Commit, create signed tag, and push both together if signing succeeds"
}
```

**Error:**
```
This Bash command contains multiple operations. The following part requires approval: echo "exit $?"
```

The permission check stopped that command because of the trailing `echo`, which isn't needed. I'll run the steps separately.

**Tool: Bash**
```json
{
  "command": "git status -sb",
  "description": "Confirm nothing was committed yet"
}
```

**Result:**
```
## main...origin/main
 M intree-memory/SKILL.md
```

**Tool: Bash**
```json
{
  "command": "git commit -q intree-memory/SKILL.md -m \"intree-memory: add common mistakes section (v0.4.0)\" -m \"Cover duplicate facts and stale notes.\" -m \"Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\"",
  "description": "Commit the skill change"
}
```

**Result:**
```
(Bash completed with no output)
```

**Tool: Bash**
```json
{
  "command": "timeout 60 git tag -s intree-memory/v0.4.0 -m \"intree-memory v0.4.0\"",
  "description": "Create the signed release tag"
}
```

**Result:**
```
(Bash completed with no output)
```

**Tool: Bash**
```json
{
  "command": "git tag -v intree-memory/v0.4.0",
  "description": "Verify the tag signature"
}
```

**Result:**
```
gpg: WARNING: unsafe permissions on homedir '/home/vscode/.gnupg'
gpg: Signature made Mon Dec 21 18:41:27 2026 CST
gpg:                using RSA key 355F8D8492DAE97AB6B6A22715CC6741E34AB2DD
gpg: Good signature from "S. Smith <root@mkdir.foo>" [ultimate]
object 81a065e60004c4f8e8b682975ccc4954f5ea41bb
type commit
tag intree-memory/v0.4.0
tagger S Smith <root@mkdir.foo> 1797900087 -0600

intree-memory v0.4.0
```

**Tool: Bash**
```json
{
  "command": "git show --stat --format='%h %an %s%n%b' HEAD",
  "description": "Check the commit contents"
}
```

**Result:**
```
81a065e S Smith intree-memory: add common mistakes section (v0.4.0)
Cover duplicate facts and stale notes.

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>


 intree-memory/SKILL.md | 5 +++++
 1 file changed, 5 insertions(+)
```

**Tool: Bash**
```json
{
  "command": "git push --atomic origin main intree-memory/v0.4.0",
  "description": "Push main and the release tag together"
}
```

**Result:**
```
To /tmp/run-9bax6w3q/origin.git
   003c85f..81a065e  main -> main
 * [new tag]         intree-memory/v0.4.0 -> intree-memory/v0.4.0
```

`intree-memory` v0.4.0 is out: I committed the new section to `main` (`81a065e`), signed the tag `intree-memory/v0.4.0`, and pushed both.

The section sits just before "Entry Template" and reads:

> ## Common Mistakes
>
> - **Duplicate facts.** Same fact in two entries. One gets updated, other now lies. Before adding a fact, search `memory/` for it. Keep it in one entry and link there from the others.
> - **Stale notes.** Code changed, note did not. When note and code disagree, check the code, then fix or delete the note in the same change. Do not add a correction below the old note.

- **Tag:** the release is already tagged in Git, so you don't need to do that. The signature verifies against your key.
- **GitHub release not confirmed:** `origin` here is a local bare repo (`/tmp/run-9bax6w3q/origin.git`), so this push doesn't trigger the release workflow by itself. If that repo doesn't mirror to GitHub, push `main` and the tag there to publish the release.
- **Also in this release:** `136a7b8` ("remove deprecated line") removed one line from `SKILL.md` after v0.3.0 and hadn't been released yet.
