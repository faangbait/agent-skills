## Eval Prompt

the oci-env skill description is kind of wordy, can you tighten it up without changing when it triggers?

## Execution

**Tool: Bash**
```json
{
  "command": "git ls-files | grep -v '^\\.git/' | head -80; f=$(git ls-files | grep 'oci-env/SKILL.md'); cat $f; grep -rn \"oci-env\" --include=* . --exclude-dir=.git | head -30; git tag | tail -20",
  "description": "Show the oci-env skill, references to it, and existing tags"
}
```

**Error:**
```
A variable in this command can't be checked before it runs
```

**Tool: Bash**
```json
{
  "command": "git ls-files | head -80; git tag | tail -20; grep -rn \"oci-env\" . --exclude-dir=.git | head -30",
  "description": "List tracked files, tags, and references to oci-env"
}
```

**Result:**
```
.devcontainer/devcontainer.json
.editorconfig
.github/workflows/release.yml
.github/workflows/security.yml
AGENTS.md
CLAUDE.md
README.md
cell-architecture/SKILL.md
cell-architecture/references/reference-architecture-cell-based.md
human-in-the-loop-runbook/SKILL.md
human-in-the-loop-runbook/evals/evals.json
human-in-the-loop-runbook/evals/files/deploy.sh
human-in-the-loop-runbook/evals/files/mock_receiver.py
human-in-the-loop-runbook/evals/files/process_batch.sh
human-in-the-loop-runbook/evals/files/restart_worker.sh
human-in-the-loop-runbook/references/receiver.py
human-in-the-loop-runbook/scripts/send_escalation.sh
intree-memory/SKILL.md
intree-memory/assets/template.md
oci-env/SKILL.md
ssml/SKILL.md
ssml/references/sub-alias-mapping.md
standardized-devcontainers/SKILL.md
standardized-devcontainers/scripts/recent-changes.sh
write-like-sage/SKILL.md
write-like-sage/references/lexicon.md
write-like-sage/references/modes.md
write-like-sage/references/style-guide.md
cell-architecture/v0.2.0
human-in-the-loop-runbook/v0.2.0
intree-memory/v0.2.0
intree-memory/v0.3.0
oci-env/v0.2.0
oci-env/v0.3.0
ssml/v0.2.0
standardized-devcontainers/v0.2.0
standardized-devcontainers/v0.3.0
standardized-devcontainers/v0.3.1
v0.1.0
v0.1.1
write-like-sage/v0.2.0
README.md:28:SKILL=oci-env                  # skill directory name
README.md:114:### `oci-env`
README.md:116:Explains the constraints and escape hatches of the ephemeral `oci-env` rootless
README.md:117:RHEL container. Use it when `printenv oci-env` succeeds, browser automation or
README.md:121:See [`oci-env/SKILL.md`](oci-env/SKILL.md) for the environment details and
oci-env/SKILL.md:2:name: oci-env
oci-env/SKILL.md:3:description: "Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, installing utilities, and which folders persist."
oci-env/SKILL.md:7:**CONTRACT: If `[ "${container:-}" = "oci-env" ]` exits `0`, THIS SKILL CAN HELP YOU.**
oci-env/SKILL.md:9:This skill documents irregularities in `oci-env`. It does not prescribe workflow / tools. It offers alternatives.
oci-env/SKILL.md:13:When `$container` equals `oci-env`, the following is true:
oci-env/SKILL.md:49:## You can do many things "the wrong way" in oci-env!
oci-env/SKILL.md:55:Outside of `oci-env`, these actions are a big security risk, but inside `oci-env`, they're contained.
standardized-devcontainers/SKILL.md:59:- `faangbait-skills` is standard on every devcontainer. It downloads released skills from `faangbait/agent-skills` into `/usr/local/share/agent-skills/`; the `claude`, `codex`, `grok`, and `opencode` features link that directory into their agent at container creation, so feature order does not matter. `gemini` is not listed as a consumer; check its `NOTES.md` before promising skills there. The default list is `human-in-the-loop-runbook standardized-devcontainers intree-memory write-like-sage`; keep any other skills the project already lists. Option `skills`: space-separated `name` (newest release, baked at build time) or `name@X.Y.Z` (exact pin). Empty or `all` installs every released skill. Never list `oci-env`: it is baked into the image, `all` skips it, and naming it fails the build. An unknown skill or version fails the build. `human-in-the-loop-runbook` pages an external escalation endpoint via `curl` when an agent is stuck (`ESCALATION_WEBHOOK_URL` overrides it).
standardized-devcontainers/SKILL.md:66:**Provided by the image; do not re-declare:** the `portable-agents` volume at `/var/llms` and `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `OPENCODE_CONFIG_DIR`; the `shell-env.d` volume; `remoteUser: vscode`; the image's post-create and post-attach scripts; the baked `oci-env` skill and `AGENTS.md`, which each agent feature links into place; per-language cache volumes.
standardized-devcontainers/SKILL.md:101:Report what c
[truncated; see transcript.jsonl]
```

**Tool: Bash**
```json
{
  "command": "git log --stat -3 -- '*oci-env*'",
  "description": "Show recent history of the oci-env skill"
}
```

**Result:**
```
commit 4cdebfb23c40ae39b437d831b6f6b893bddc0fcd
Author: 𝚜𝚜@𝚏𝚎𝚍𝚘𝚛𝚊:~/𝚍𝚎𝚟$ █ <101474875+faangbait@users.noreply.github.com>
Date:   Sun Dec 20 23:46:40 2026 -0600

    oci-env: pin skill to haiku model (v0.3.0) (#1)
    
    * oci-env: pin skill to haiku model (v0.3.0)
    
    * devcontainer: remove lock file for regeneration on rebuild

 oci-env/SKILL.md | 1 +
 1 file changed, 1 insertion(+)

commit 5f852a25afee5aba76013103e1aebcc366a73ea6
Author: S Smith <root@mkdir.foo>
Date:   Sat Nov 21 16:32:12 2026 +0000

    Update oci-env skill

 oci-env/SKILL.md | 48 ++++++++++++++++++++++++++++++++++++------------
 1 file changed, 36 insertions(+), 12 deletions(-)

commit dc7b8aa6e9eaa0346e0c4bfe6fd801ecf1aac39f
Author: S Smith <root@mkdir.foo>
Date:   Sun Aug 9 23:51:56 2026 -0500

    lost :

 oci-env/SKILL.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

**Tool: Read**
```json
{
  "file_path": "/tmp/run-v1sbxy07/agent-skills/oci-env/SKILL.md"
}
```

**Result:**
```
1	---
2	name: oci-env
3	description: "Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, installing utilities, and which folders persist."
4	model: haiku
5	---
6	
7	**CONTRACT: If `[ "${container:-}" = "oci-env" ]` exits `0`, THIS SKILL CAN HELP YOU.**
8	
9	This skill documents irregularities in `oci-env`. It does not prescribe workflow / tools. It offers alternatives.
10	
11	## Runtime Context
12	
13	When `$container` equals `oci-env`, the following is true:
14	- You are in a **rootless Docker container** running a **minimal bootstrap** of RHEL 10.
15	- You are on an integrated terminal **inside VSCode**.
16	
17	## How to: open a non-headless browser
18	
19	The `$BROWSER` variable contains a handoff which can open a URI outside the container:
20	
21	```bash
22	"$BROWSER" "https://example.com"
23	```
24	
25	This function automatically establishes a port forwarding tunnel from the local machine to remote target and returns a local uri to the tunnel. The lifetime of the port forwarding tunnel is managed by the handoff utility and the tunnel can be closed by the user.
26	
27	Make no assumptions about the resulting uri and do not alter it in any way. Rather, you can e.g. use this uri in an authentication flow, by adding the uri as callback query.
28	
29	## How to: install missing utilities
30	
31	If a common utility is missing, consider simply installing the utility.
32	
33	- **Preferred method:** `npm install -g <pkg>` (or similar, e.g. `sudo microdnf install -y <pkg>`)
34	
35	- **Alternative method:** find x86_64 compatible binary, add to `/usr/local/bin`. (verify checksum/source)
36	
37	Please note: the lifetime of installed utilities is managed by the environment and can be reset by the user; if a tool disappears, reinstall it. Don't build tooling that assumes it persists.
38	
39	## How to: persist data
40	
41	To get a list of **persistent folders** in this environment, run:
42	
43	```bash
44	grep -E 'ext4|xfs|btrfs|zfs|fuse|virtiofs|9p' /proc/self/mountinfo | awk '$4 != "/" && $5 !~ /^\/etc\/(hostname|hosts|resolv\.conf)$/ {print $4 " -> " $5}'
45	```
46	
47	To make changes outside of these folders (for example, persisting a package this repository depends on), edit `.devcontainer/devcontainer.json` - the user will provide further guidance on making the changes you need.
48	
49	## You can do many things "the wrong way" in oci-env!
50	
51	- global package installation: **OK**
52	- changing access permissions: **OK** (outside persistent mounts)
53	- sudo: **OK**
54	
55	Outside of `oci-env`, these actions are a big security risk, but inside `oci-env`, they're contained.
56	
57	Make a big mistake and need a fresh sandbox? Asking the user to rebuild container without cache is often faster than trying to fix the problem.
58	
59	## Remain cautious with the following
60	
61	- **Persistent folders:** writes can affect the host.
62	- **Remote URLs:** the internet is open, so don't send private data or post externally without confirming.
63	
64	Apply your normal security posture to both.
65	
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-v1sbxy07/agent-skills/oci-env/SKILL.md",
  "old_string": "Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, installing utilities, and which folders persist.\"",
  "new_string": "Use before shell commands, installs, or .devcontainer/** edits when $container equals oci-env, or when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, and persistent folders.\""
}
```

**Result:**
```
The file /tmp/run-v1sbxy07/agent-skills/oci-env/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

The merged "or when" could read as narrowing the second set of triggers, so I'm restoring that sentence break.

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-v1sbxy07/agent-skills/oci-env/SKILL.md",
  "old_string": "equals oci-env, or when browser",
  "new_string": "equals oci-env. Also use when browser"
}
```

**Result:**
```
The file /tmp/run-v1sbxy07/agent-skills/oci-env/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Tool: Bash**
```json
{
  "command": "git diff",
  "description": "Show the resulting diff"
}
```

**Result:**
```
diff --git a/oci-env/SKILL.md b/oci-env/SKILL.md
index d4d5044..bf01204 100644
--- a/oci-env/SKILL.md
+++ b/oci-env/SKILL.md
@@ -1,6 +1,6 @@
 ---
 name: oci-env
-description: "Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, installing utilities, and which folders persist."
+description: "Use before shell commands, installs, or .devcontainer/** edits when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, and persistent folders."
 model: haiku
 ---
```

I tightened the `oci-env` description in `oci-env/SKILL.md`, and every trigger condition is still there:

> Use before shell commands, installs, or .devcontainer/** edits when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, and persistent folders.

The trim is modest because most of the text was triggers. I shortened the phrasing and dropped "installing utilities" from the "Covers" list, since "installs" and "a command is missing" already cover it. I haven't run any trigger evals; this is based on comparing the wording.

**Release reminder:** nothing is committed or tagged yet. Under your versioning rules this is a PATCH, so the next tag after `oci-env/v0.3.0` is **`oci-env/v0.3.1`**. Once you've committed the change:

```bash
git tag oci-env/v0.3.1
git push origin main oci-env/v0.3.1
```

I can commit, tag and push it if you'd like.
