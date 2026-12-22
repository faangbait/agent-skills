I cleaned up `cell-architecture/SKILL.md` and released it as **v0.2.1**. Commit `0dddf27` and the signed tag `cell-architecture/v0.2.1` are both pushed to `main`. It's a patch bump because only the wording changed, and I left the trigger `description` alone.

I found no outright typos, so these are all clarity fixes:
- **Cell vs. microservice:** the text said a cell "is not a single microservice", then said a single microservice can be a valid cell. It now says a cell isn't the same thing as a microservice, and that the smallest valid cell is one microservice with its gateway.
- **Intra-cell communication:** "free… the cell team's business" is now "unrestricted… The cell's team decides how it works".
- **Inter-cell communication:** "Prefer asynchronous" is now "Prefer asynchronous communication".
- **Directions:** each one now says who is calling whom, and "channels" is explained as web, mobile and IoT.
- **Offers:** now defined as the capabilities a cell exposes.
- **Security:** I spelled out STS and IdP, and fixed a run-on sentence and a grammar slip.
- **Mutable cells:** now says individual components can be updated in place.
- **Use cases:** the text said section 5 lists API products "and others", but API products is the only use case there. It now says that, and mentions the reference implementations in the same section.

**Check the GitHub release:** `origin` here is a local repo (`/tmp/run-5ba79fqv/origin.git`), not GitHub. The workflow that builds the release packages only runs once the tag reaches GitHub. If that local repo doesn't sync there automatically, run this from a clone with GitHub access:

`git push <github-remote> main cell-architecture/v0.2.1`
