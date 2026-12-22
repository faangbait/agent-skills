I tightened the `oci-env` description in `oci-env/SKILL.md`, and every trigger condition is still there:

> Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env, or when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, and persistent folders.

- **Merged:** the two "Use…" sentences are now one.
- **Dropped:** "installing utilities" is gone from the "Covers" list, since "installing tools" and "a command is missing" already cover it.

The cut is small because most of the text is trigger conditions. I haven't run a trigger eval, so "no change in triggering" is based on comparing the wording.

The change isn't committed yet, and users won't get it until it's tagged. Two questions:

1. **Is this ready to release?**
2. **Is a patch bump right?** I recommend patch, `oci-env/v0.3.0` -> `oci-env/v0.3.1`, because this only changes phrasing and doesn't narrow or broaden the triggers.

If you say yes to both, I'll commit, push, and tag it.
