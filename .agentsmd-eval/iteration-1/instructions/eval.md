# AGENTS.md

## Releasing New Skill Versions

The skills in this repository follow Semantic Versioning v2.

**Format:** `skill-name/v{MAJOR}.{MINOR}.{PATCH}`

### Finish skill changes with a release decision

Pushing the tag is what publishes a skill; a commit without one never reaches users. Whenever you change files in a skill's directory, end your work by asking the user (with your question tool if you have one, otherwise as the last thing in your reply):

1. **Is this ready to release?**
2. **Is this a major, minor, or patch bump?** Recommend one using the rules below, and show the resulting tag, e.g. `oci-env/v0.3.0` -> `oci-env/v0.3.1`. Find the skill's latest tag with `git fetch --tags && git tag --list 'skill-name/v*' --sort=-v:refname`.

Skip any question the user has already answered. Once you know both answers, carry out the release yourself rather than handing back commands:

1. Commit only the files belonging to this change, and push the commit.
2. Tag that commit and push the tag by name: `git push origin skill-name/vX.Y.Z`. A plain `git push` does not send tags.
3. Confirm to the user that both the commit and the tag are on the remote.

If the change isn't ready, don't tag it; tell the user it remains unreleased.

### Increment rules

Treat the skill's entire bundle -- its `SKILL.md` instructions, trigger descriptions, schemas, and bundled scripts -- as a single versioned public API

**MAJOR (X.0.0)** applies when:
**Breaking changes** that alter how an agent triggers, calls, or consumes the skill.

- Renaming the skill identifier or required CLI flags/arguments
- Adding new **required** inputs or removing/renaming expected output fields
- Changing the core workflow or tool-calling assumptions in `SKILL.md` such that existing calling agents fail or behave unpredictably
- Narrowing the `description` trigger scope so prompts that previously activated the skill no longer match

**MINOR (0.X.0)** applies when:
**Backward-compatible additions** that expand capabilities without breaking existing workflows.

- Adding new **optional** parameters, flags, or input fields
- Adding new fields to the output payload
- Supporting a new sub-workflow, framework, or file type in `SKILL.md`
- Broadening the `description` metadata to handle new use cases while preserving existing triggers

**PATCH (0.0.X)** applies when:
**Non-breaking fixes and refinements** that improve reliability, clarity, or efficiency.

- Clarifying ambiguous wording in `SKILL.md` to reduce hallucinations or edge-case errors
- Optimizing prompt phrasing to save context tokens without altering output structure
- Fixing bugs in helper `scripts/` or updating broken documentation links in references/
- Adding logging or performance improvements
