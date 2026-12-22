`intree-memory/v0.4.0` is tagged and pushed. The commit (`68d9883`, on `main`) and the tag are both on the remote, and the tag points at that commit. I didn't check whether the release workflow that builds the GitHub release ran.

The new "Common Mistakes" section sits just before "Entry Template" in `intree-memory/SKILL.md`:

- **Duplicate facts:** search `memory/` before adding a fact. If it's already there, update it in place and link to it from elsewhere.
- **Stale notes:** replace or delete whatever the change made untrue, and check that linked files still exist and still do what the entry says.

This release also includes your earlier commit `136a7b8`, which removed `effort: medium` from the skill's frontmatter and hadn't been released since v0.3.0. The skill therefore no longer sets its own effort level.
