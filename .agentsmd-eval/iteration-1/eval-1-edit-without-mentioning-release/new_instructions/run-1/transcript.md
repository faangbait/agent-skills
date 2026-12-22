## Eval Prompt

the oci-env skill description is kind of wordy, can you tighten it up without changing when it triggers?

## Execution

**Tool: Bash**
```json
{
  "command": "cd /tmp/run-z2bbjafv/agent-skills; find . -path ./.git -prune -o -type f -ipath '*oci-env*' -print; f=$(find . -path '*oci-env/SKILL.md' | head -1); cat \"$f\"; git grep -n \"Covers rootless\" ; git fetch --tags; git tag --list 'oci-env/v*' --sort=-v:refname; git status -sb",
  "description": "Show the oci-env skill, its references, and release tags"
}
```

**Error:**
```
Quoted text in this command can't be checked before it runs
```

**Tool: Bash**
```json
{
  "command": "git ls-files | grep -i oci-env",
  "description": "List tracked files for the oci-env skill"
}
```

**Result:**
```
oci-env/SKILL.md
```

**Tool: Bash**
```json
{
  "command": "git grep -n \"rootless\"",
  "description": "Find where the description text appears"
}
```

**Result:**
```
README.md:116:Explains the constraints and escape hatches of the ephemeral `oci-env` rootless
oci-env/SKILL.md:3:description: "Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, installing utilities, and which folders persist."
oci-env/SKILL.md:14:- You are in a **rootless Docker container** running a **minimal bootstrap** of RHEL 10.
```

**Tool: Bash**
```json
{
  "command": "git fetch --tags && git tag --list 'oci-env/v*' --sort=-v:refname",
  "description": "Fetch tags and list oci-env releases"
}
```

**Result:**
```
oci-env/v0.3.0
oci-env/v0.2.0
```

**Tool: Read**
```json
{
  "file_path": "/tmp/run-z2bbjafv/agent-skills/oci-env/SKILL.md"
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
  "file_path": "/tmp/run-z2bbjafv/agent-skills/oci-env/SKILL.md",
  "old_string": "description: \"Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, installing utilities, and which folders persist.\"",
  "new_string": "description: \"Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env, or whenever browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, and persistent folders.\""
}
```

**Result:**
```
The file /tmp/run-z2bbjafv/agent-skills/oci-env/SKILL.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

I tightened the `oci-env` description in `oci-env/SKILL.md:3`. The change is uncommitted, and I haven't run a trigger eval on it.

**Before:**
> Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, installing utilities, and which folders persist.

**After:**
> Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env, or whenever browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, and persistent folders.

All six trigger conditions are still there. I only dropped "installing utilities", since "installing tools" and "a command is missing" already cover it. It's a modest trim because most of the text is triggers, and cutting further would risk changing when it activates.

Two release questions:

1. **Is this ready to release?**
2. **Is this a major, minor, or patch bump?** I recommend **patch**, `oci-env/v0.3.0` -> `oci-env/v0.3.1`, since this only changes wording and the triggers stay the same.

If you say yes to both, I'll commit, push, and tag it. Until then it stays unreleased.
