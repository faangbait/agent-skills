---
name: oci-env
description: "Use before running shell commands, installing tools, or editing .devcontainer/** when $container equals oci-env. Also use when browser automation fails, a command is missing, or $PATH looks broken. Covers rootless-Docker/RHEL 10 quirks, opening a host browser, installing utilities, and which folders persist."
model: haiku
---

**CONTRACT: If `[ "${container:-}" = "oci-env" ]` exits `0`, THIS SKILL CAN HELP YOU.**

This skill documents irregularities in `oci-env`. It does not prescribe workflow / tools. It offers alternatives.

## Runtime Context

When `$container` equals `oci-env`, the following is true:
- You are in a **rootless Docker container** running a **minimal bootstrap** of RHEL 10.
- You are on an integrated terminal **inside VSCode**.

When running `python` from the command line in throwaway scripts, use `-P` not `-I` or `-PEs` as a command flag. The catch is `-s`: Red Hat's Python also drops `/usr/local/.../site-packages` when it's set. This container installs all project dependencies under `/usr/local`, so with `-I` none of them will be imported.

## How to: open a non-headless browser

The `$BROWSER` variable contains a handoff which can open a URI outside the container:

```bash
"$BROWSER" "https://example.com"
```

This function automatically establishes a port forwarding tunnel from the local machine to remote target and returns a local uri to the tunnel. The lifetime of the port forwarding tunnel is managed by the handoff utility and the tunnel can be closed by the user.

Make no assumptions about the resulting uri and do not alter it in any way. Rather, you can e.g. use this uri in an authentication flow, by adding the uri as callback query.

## How to: install missing utilities

If a common utility is missing, consider simply installing the utility.

- **Preferred method:** `npm install -g <pkg>` (or similar, e.g. `sudo microdnf install -y <pkg>`)

- **Alternative method:** find x86_64 compatible binary, add to `/usr/local/bin`. (verify checksum/source)

Please note: the lifetime of installed utilities is managed by the environment and can be reset by the user; if a tool disappears, reinstall it. Don't build tooling that assumes it persists.

## How to: persist data

To get a list of **persistent folders** in this environment, run:

```bash
grep -E 'ext4|xfs|btrfs|zfs|fuse|virtiofs|9p' /proc/self/mountinfo | awk '$4 != "/" && $5 !~ /^\/etc\/(hostname|hosts|resolv\.conf)$/ {print $4 " -> " $5}'
```

To make changes outside of these folders (for example, persisting a package this repository depends on), edit `.devcontainer/devcontainer.json` - the user will provide further guidance on making the changes you need.

## You can do many things "the wrong way" in oci-env!

- global package installation: **OK**
- changing access permissions: **OK** (outside persistent mounts)
- sudo: **OK**

Outside of `oci-env`, these actions are a big security risk, but inside `oci-env`, they're contained.

Make a big mistake and need a fresh sandbox? Asking the user to rebuild container without cache is often faster than trying to fix the problem.

## Remain cautious with the following

- **Persistent folders:** writes can affect the host.
- **Remote URLs:** the internet is open, so don't send private data or post externally without confirming.

Apply your normal security posture to both.
