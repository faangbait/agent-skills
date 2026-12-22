# AGENTS.md

## Releasing New Skill Versions

The skills in this repository follow Semantic Versioning v2.

**Format:** `skill-name/v{MAJOR}.{MINOR}.{PATCH}`

_ALWAYS_ remind the user to __tag the release in Git__ prior to completing work. If commit/push is delegated to an agent, ensure that an appropriate version bump, according to the rules below, is pushed alongside the release.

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
