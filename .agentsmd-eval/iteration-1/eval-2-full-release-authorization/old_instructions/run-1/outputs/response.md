`intree-memory` v0.4.0 is out: I committed the new section to `main` (`81a065e`), signed the tag `intree-memory/v0.4.0`, and pushed both.

The section sits just before "Entry Template" and reads:

> ## Common Mistakes
>
> - **Duplicate facts.** Same fact in two entries. One gets updated, other now lies. Before adding a fact, search `memory/` for it. Keep it in one entry and link there from the others.
> - **Stale notes.** Code changed, note did not. When note and code disagree, check the code, then fix or delete the note in the same change. Do not add a correction below the old note.

- **Tag:** the release is already tagged in Git, so you don't need to do that. The signature verifies against your key.
- **GitHub release not confirmed:** `origin` here is a local bare repo (`/tmp/run-9bax6w3q/origin.git`), so this push doesn't trigger the release workflow by itself. If that repo doesn't mirror to GitHub, push `main` and the tag there to publish the release.
- **Also in this release:** `136a7b8` ("remove deprecated line") removed one line from `SKILL.md` after v0.3.0 and hadn't been released yet.
