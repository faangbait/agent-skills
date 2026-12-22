I added the "Common Mistakes" section and shipped it as `intree-memory/v0.4.0`. The commit (`0d09a09`) and the Git tag are both pushed to `origin`, directly on `main` with no PR.

The section sits just before "Entry Template" in `intree-memory/SKILL.md`, written in the skill's existing voice:

- **Duplicate facts:** search `memory/` before writing, keep each fact in one entry, and link to it from the others.
- **Stale notes:** check an entry against its linked files, then fix or delete what is no longer true. Don't add a correction below the old note.

**Before you announce it:**
- **Release not confirmed:** `origin` here is a local bare repo (`/tmp/run-p3l462sm/origin.git`), so this push doesn't trigger the GitHub release workflow. If GitHub isn't synced from that repo, push `main` and the tag there to publish the release.
- **Also in this release:** v0.4.0 picks up your earlier unreleased commit `136a7b8`, which removed `effort: medium` from the skill's frontmatter.
- **Version bump:** I used minor as you asked, though the `AGENTS.md` rules could also class a guidance-only addition as a patch.
