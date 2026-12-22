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
