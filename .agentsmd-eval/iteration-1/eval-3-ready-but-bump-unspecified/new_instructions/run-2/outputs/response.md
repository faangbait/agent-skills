The `cell-architecture/SKILL.md` fixes are committed and pushed to `main` (`767cda5`). They **aren't released yet**, because I need you to confirm the version bump before I tag.

I found no spelling mistakes, so these are all wording fixes:

- **Cell definition:** "A cell is not a single microservice" contradicted the line saying a single microservice with its gateway is a valid cell. It now says a cell is "not the same thing as a microservice".
- **Intra-cell communication:** "free… the cell team's business" now says components call each other freely, and that how they do so is up to the owning team.
- **Inter-cell communication:** "Prefer asynchronous" was missing its noun, so I added "communication".
- **Directions:** "channels" is now explained as web, mobile and IoT, matching the reference.
- **Security:** I fixed a run-on sentence about the gateway swapping tokens.
- **Delivery:** "Mutable cells update single components" now says components in a mutable cell can be updated individually.
- **Use cases:** The text promised API products "and others" in section 5, but API products is the only use case there. It now says so, and mentions the reference implementations and real-world examples in that section.

The trigger description and workflow are unchanged.

**Is this a major, minor, or patch bump?** I recommend **patch**, since these only clarify wording: `cell-architecture/v0.2.0` -> `cell-architecture/v0.2.1`. If you agree, I'll tag `767cda5` and push the tag, which publishes it.
