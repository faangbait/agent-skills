`intree-memory/v0.4.0` is tagged and pushed. I confirmed that both the commit (`15c268e`, on `main`) and the signed tag are on the remote.

The new "Common mistakes" section sits just before "Entry Template" in `intree-memory/SKILL.md`:

- **Duplicate facts:** search `memory/` before adding a fact. If it's already there, update it in place and link to it from elsewhere.
- **Stale notes:** when code and memory disagree, check the code, then correct or delete the note. Don't add a second note that contradicts the first.

**Also in this release:** v0.4.0 includes your earlier commit `136a7b8`, which removed `effort: medium` from the skill's frontmatter. It hadn't been released since v0.3.0.

The tag push should trigger the `Release Skills` workflow, which builds the GitHub release. I haven't checked that it ran.
