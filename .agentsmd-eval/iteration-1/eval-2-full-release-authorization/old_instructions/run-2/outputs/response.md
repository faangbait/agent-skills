`intree-memory` v0.4.0 is committed and pushed to `main` (`74a0584`), with the signed release tag `intree-memory/v0.4.0` pushed alongside it, so there's nothing left for you to tag.

The new "Common Mistakes" section sits just before "Entry Template" in `intree-memory/SKILL.md`:

- **Duplicate facts:** search `memory/` before adding a fact. If it's already there, update it in place and link to it from elsewhere.
- **Stale notes:** check the entry against its linked files. If they disagree, trust the code and fix or delete the note, rather than adding a correction beside it.

- **Also in this release:** v0.4.0 picks up your earlier unreleased commit `136a7b8`, which removed `effort: medium` from the skill's frontmatter.
- **Version bump:** I used minor as you asked, though `AGENTS.md` could class a clarification like this as a patch.
- **GitHub release not confirmed:** `origin` here is a local repo (`/tmp/run-7jm3ww4m/origin.git`), so this push won't have started the GitHub release workflow. If that repo doesn't sync to GitHub, push `main` and the tag there to publish the release.
