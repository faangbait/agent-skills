I cleaned up the wording in `cell-architecture/SKILL.md`, then committed it to `main` and pushed it as `07ee6ba`. I also **tagged the release in Git** as `cell-architecture/v0.2.1` and pushed the tag, so you don't need to tag it yourself.

**The GitHub release may not have run:** `origin` here is a local bare repo (`/tmp/run-783sy5tq/origin.git`), not GitHub. The release workflow only runs when the tag reaches GitHub. If that repo doesn't sync there, push `main` and the tag to GitHub yourself.

There were no real typos, so these are all clarity fixes:
- **Intra-cell communication:** "free… the cell team's business" now says it's unrestricted and up to the team that owns the cell.
- **Inter-cell communication:** "Prefer asynchronous" is now "Prefer asynchronous communication", and "a dependency" is now "a cell it depends on".
- **Security:** I fixed a run-on sentence and an ambiguous "it". It now says the gateway must control which other cells can call this cell.
- **Delivery:** it now says that in a mutable cell, only the changed component is redeployed.
- **Greenfield/brownfield:** "a brownfield one" is now "a brownfield design", and "Mixing both" is now "Combining the two approaches".
- **Use cases:** the text promised API products "and others" in section 5, but API products is the only use case there. It now mentions API products and the reference implementations that section also lists.

It's a patch bump because the guidance and the trigger description haven't changed.
