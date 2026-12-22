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
