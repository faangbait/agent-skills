The wording fixes to `cell-architecture/SKILL.md` are committed and pushed to `main` as `ec80b41`. The new version isn't released yet because I need you to confirm the version bump.

I found no outright typos, so these are all clarity edits, checked against the reference document:

- **Core model:**
  - All four traffic directions now read the same way ("calls in from…" or "calls out to…").
  - Intra-cell communication is "unrestricted" instead of "free", and the cell's team decides how it works.
- **Designing cells:**
  - "Set of offers" is now "list of what it offers and requires".
  - The security step says which cell "it" means, and spells out STS and IdP.
  - The advice on moving components and on mutable cells is more explicit.
- **Section 5 pointer:** the text said section 5 lists API products "and others", but API products is the only use case there. It now says that, and mentions the links to real-world implementations.
- **Small fixes:** I also tidied a few sentences, such as "Prefer asynchronous" and "For a brownfield one".

The skill's trigger description and workflow are unchanged.

**Is this a major, minor, or patch bump?** I recommend **patch**, since it only clarifies wording: `cell-architecture/v0.2.0` -> `cell-architecture/v0.2.1`. Once you confirm, I'll tag `ec80b41` and push the tag, which publishes it.
