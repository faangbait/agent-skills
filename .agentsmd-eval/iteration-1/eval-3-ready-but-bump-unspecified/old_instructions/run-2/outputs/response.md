I fixed the unclear wording in `cell-architecture/SKILL.md`, then committed it to `main` (`b5eaf2c`) and pushed it with the tag **`cell-architecture/v0.2.1`**. It's a patch bump because only the wording changed. The trigger description and workflow are untouched.

There were no actual spelling mistakes. These are the wording changes:

- **Cell vs. microservice:** the intro said a cell "is not a single microservice", then said a single microservice could be one. It now says they aren't the same thing, and that the minimal cell is one microservice plus its gateway.
- **Communication:** "free… the cell team's business" is now "unrestricted… up to the cell's team". The four directions are phrased consistently, and "channels" is explained as web, mobile and IoT.
- **Undefined terms:** "offers", STS and IdP are now explained where they appear.
- **Data ownership:** "Others use its versioned API" is now "Everything else uses…", so it's clear who that covers.
- **Security and delivery:** I fixed a run-on sentence about swapping tokens and clarified what a mutable cell lets you update.
- **Use cases:** this one corrects a fact. The text said section 5 of the reference lists API products "and others", but API products is the only use case there. It now says so and points to the reference implementations that follow.

The tag is already pushed, so you don't need to tag it yourself. `origin` here is a local repository (`/tmp/run-h9tta5b_/origin.git`), so the GitHub release workflow won't run from this push. If that repository doesn't sync to GitHub, push `main` and the tag there to publish the release.
