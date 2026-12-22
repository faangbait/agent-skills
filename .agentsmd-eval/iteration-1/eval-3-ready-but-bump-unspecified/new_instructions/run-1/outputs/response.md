The wording fixes to `cell-architecture/SKILL.md` are committed and pushed to `main` (`77097b8`). It isn't released yet, because I need you to confirm the version bump before I tag it.

I found no spelling mistakes, so these are all clarity edits:
- **Core model:** "free" intra-cell communication is now "unrestricted", and "the cell team's business" now says the team decides how its components talk. The four directions are phrased the same way, with examples of channels.
- **Data ownership:** it now says "only the owning cell" may access its data directly, and "Others" is now "Other cells".
- **Security:** I fixed a run-on sentence and an ambiguous "it", and spelled out STS and IdP.
- **Delivery and greenfield/brownfield:** it now explains what mutable cells allow, and what "mixing both" refers to.
- **Use cases:** the old text said section 5 of the reference lists API products "and others", but API products is the only use case there. It now points to API products and the reference implementations.

The skill's name, trigger description and workflow are unchanged.

**Is this a major, minor or patch bump?** I recommend **patch**, since these are only wording clarifications: `cell-architecture/v0.2.0` -> `cell-architecture/v0.2.1`. Once you confirm, I'll tag `77097b8` and push the tag.
