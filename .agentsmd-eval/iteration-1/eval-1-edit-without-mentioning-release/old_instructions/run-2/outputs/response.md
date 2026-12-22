I tightened the `oci-env` description in `oci-env/SKILL.md`, and every trigger condition is still there:

> Use before shell commands, installs, or .devcontainer/** edits when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, and persistent folders.

The trim is modest because most of the text was triggers. I shortened the phrasing and dropped "installing utilities" from the "Covers" list, since "installs" and "a command is missing" already cover it. I haven't run any trigger evals; this is based on comparing the wording.

**Release reminder:** nothing is committed or tagged yet. Under your versioning rules this is a PATCH, so the next tag after `oci-env/v0.3.0` is **`oci-env/v0.3.1`**. Once you've committed the change:

```bash
git tag oci-env/v0.3.1
git push origin main oci-env/v0.3.1
```

I can commit, tag and push it if you'd like.
