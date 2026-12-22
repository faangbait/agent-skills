I tightened the description in `oci-env/SKILL.md:3`:

> Use before shell commands, tool installs, or .devcontainer/** edits when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, and persistent folders.

It's only a modest trim, because most of the original text was trigger conditions. All of those are still there. The second sentence is unchanged, so those triggers still apply even when `$container` isn't `oci-env`. The only thing I dropped was "installing utilities" from the "Covers" list, since "tool installs" already says it. I haven't run any trigger evals; this is based on comparing the wording.

**Before you release:** this is a PATCH bump under your versioning rules, so remember to tag it. The latest tag is `oci-env/v0.3.0`, so once the change is committed:

```bash
git tag oci-env/v0.3.1
git push origin oci-env/v0.3.1
```

I haven't committed or tagged anything. If you'd like, I can do the commit, tag and push.
