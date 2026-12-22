I tightened the `oci-env` description in `oci-env/SKILL.md`. It now reads:

> Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, host browser, installs, persistent folders.

It's a modest trim because most of the text is trigger conditions. I kept all of those, including the `$container` check, and only shortened the "Covers…" list and the "Also use when" phrasing. I haven't run any trigger evals; this is based on the wording alone.

The change is uncommitted. Two questions about releasing it:

1. **Is this ready to release?**
2. **Is this a major, minor, or patch bump?** I recommend a **patch**, `oci-env/v0.3.0` -> `oci-env/v0.3.1`, since it only trims wording and leaves the trigger conditions the same.

If you say yes to both, I'll commit, push and tag it.
