## Eval Prompt

the oci-env skill description is kind of wordy, can you tighten it up without changing when it triggers?

## Execution

**Tool: Bash**
```json
{
  "command": "git ls-files | grep -v -E '^(write-like-sage|agentsmd-eval)/' | head -60; grep -rn \"0\\.3\\.0\\|oci-env\" --include=* . --exclude-dir=.git | head -40; git tag | tail; f=$(git ls-files | grep 'oci-env/SKILL.md'); head -40 $f",
  "description": "Locate the oci-env skill, its version references, and tags"
}
```

**Error:**
```
A variable in this command can't be checked before it runs
```

**Tool: Bash**
```json
{
  "command": "git ls-files | grep -i oci-env; grep -rnI \"0\\.3\\.0\\|oci-env\" . --exclude-dir=.git | head -40; git tag | tail",
  "description": "Locate the oci-env skill, version references, and tags"
}
```

**Result:**
```
oci-env/SKILL.md
README.md:28:SKILL=oci-env                  # skill directory name
README.md:114:### `oci-env`
README.md:116:Explains the constraints and escape hatches of the ephemeral `oci-env` rootless
README.md:117:RHEL container. Use it when `printenv oci-env` succeeds, browser automation or
README.md:121:See [`oci-env/SKILL.md`](oci-env/SKILL.md) for the environment details and
standardized-devcontainers/SKILL.md:59:- `faangbait-skills` is standard on every devcontainer. It downloads released skills from `faangbait/agent-skills` into `/usr/local/share/agent-skills/`; the `claude`, `codex`, `grok`, and `opencode` features link that directory into their agent at container creation, so feature order does not matter. `gemini` is not listed as a consumer; check its `NOTES.md` before promising skills there. The default list is `human-in-the-loop-runbook standardized-devcontainers intree-memory write-like-sage`; keep any other skills the project already lists. Option `skills`: space-separated `name` (newest release, baked at build time) or `name@X.Y.Z` (exact pin). Empty or `all` installs every released skill. Never list `oci-env`: it is baked into the image, `all` skips it, and naming it fails the build. An unknown skill or version fails the build. `human-in-the-loop-runbook` pages an external escalation endpoint via `curl` when an agent is stuck (`ESCALATION_WEBHOOK_URL` overrides it).
standardized-devcontainers/SKILL.md:66:**Provided by the image; do not re-declare:** the `portable-agents` volume at `/var/llms` and `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `OPENCODE_CONFIG_DIR`; the `shell-env.d` volume; `remoteUser: vscode`; the image's post-create and post-attach scripts; the baked `oci-env` skill and `AGENTS.md`, which each agent feature links into place; per-language cache volumes.
standardized-devcontainers/SKILL.md:101:Report what changed, what was preserved, and what needs the user's decision. Config edits take effect only after a container rebuild; tell the user to rebuild rather than attempting it from inside the container (when `$container` is `oci-env`, also follow the `oci-env` skill). Do not edit the upstream repos.
oci-env/SKILL.md:2:name: oci-env
oci-env/SKILL.md:3:description: "Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, installing utilities, and which folders persist."
oci-env/SKILL.md:7:**CONTRACT: If `[ "${container:-}" = "oci-env" ]` exits `0`, THIS SKILL CAN HELP YOU.**
oci-env/SKILL.md:9:This skill documents irregularities in `oci-env`. It does not prescribe workflow / tools. It offers alternatives.
oci-env/SKILL.md:13:When `$container` equals `oci-env`, the following is true:
oci-env/SKILL.md:49:## You can do many things "the wrong way" in oci-env!
oci-env/SKILL.md:55:Outside of `oci-env`, these actions are a big security risk, but inside `oci-env`, they're contained.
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
```

**Tool: Read**
```json
{
  "file_path": "/tmp/run-4ballh5u/agent-skills/oci-env/SKILL.md",
  "limit": 12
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
```

**Tool: Edit**
```json
{
  "replace_all": false,
  "file_path": "/tmp/run-4ballh5u/agent-skills/oci-env/SKILL.md",
  "old_string": "description: \"Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, installing utilities, and which folders persist.\"",
  "new_string": "description: \"Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env, or whenever browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, host browser handoff, and folder persistence.\""
}
```

**Result:**
```
The file /tmp/run-4ballh5u/agent-skills/oci-env/SKILL.md has been updated successfully.
```

I tightened the `oci-env` description in `oci-env/SKILL.md:3`. I haven't run any trigger evals on it.

> Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env, or whenever browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, host browser handoff, and folder persistence.

- **Triggers:** all six conditions are still there. The last three still apply without the `$container` check, as before.
- **Cuts:** I merged the two "use when" sentences and shortened the "Covers" list. "Installing utilities" is gone from that list because "installing tools" already covers it.

The saving is modest, since most of the text is trigger conditions. Cutting further would risk changing when it fires.

**Release reminder:** this is a PATCH bump under your versioning rules, and the latest `oci-env` tag is `v0.3.0`. Nothing is committed yet. Once it is, tag the release in Git:

```
git tag oci-env/v0.3.1
git push origin oci-env/v0.3.1
```

I can commit, tag and push it if you'd like.
