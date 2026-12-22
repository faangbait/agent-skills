`intree-memory/v0.4.0` is released (up from `v0.3.0`). I checked the remote: commit `a2f179a` is on `main`, and the signed tag points to it.

The new "Common Mistakes" section sits just before "Entry Template" in `intree-memory/SKILL.md`:

- **Duplicate facts:** search `memory/` before adding, and update an existing fact in place. If two subsystems need it, keep it in one entry and link to it from the other.
- **Stale notes:** check entries against the files they link. Fix or delete what's no longer true instead of adding a correction underneath.

This release also includes your earlier commit `136a7b8`, which removed `effort: medium` from the skill's frontmatter. It landed after `v0.3.0` and hadn't been released yet, so users will now get that change too.
