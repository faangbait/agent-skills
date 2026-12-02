---
name: standardized-devcontainers
description: Audit and migrate a repository's dev container config (.devcontainer/devcontainer.json, .devcontainer.json, devcontainer-lock.json) to the faangbait standard - a prebuilt faangbait/workspaces image plus ghcr.io/faangbait/dnf-features features (agents, secure-containers, terraform, ...) and a pinned lock file. Use when the user asks to standardize, normalize, audit, migrate, fix, update, or add a devcontainer or dev container, when a repo's .devcontainer is missing, hand-built, or stale, or when devcontainer features, agent skills, or the lock file are out of date. Starts by reading recent commits of the repos that build these images and features.
---

The standard is defined by two upstream repos that change often. Do not trust a remembered standard: read what changed first, then audit.

- `faangbait/devcontainers` builds the `faangbait/workspaces:<tag>` images.
- `faangbait/dnf-features` builds the features (`ghcr.io/faangbait/dnf-features/<id>:1`).

## 1. Read recent upstream changes first

```bash
scripts/recent-changes.sh            # --limit N for more history (default 25)
```

It reads `/workspaces/devcontainers` and `/workspaces/dnf-features` (override with `DEVCONTAINERS_REPO` / `DNF_FEATURES_REPO`), or shallow-clones them when absent. It prints image targets, ADR status, feature ids and versions, and recent commits with changed files. If it can reach neither a checkout nor GitHub, say so and continue with section 2, flagged as possibly stale.

Then read what the commits point at, only where relevant to the project being audited:
- `docs/ADR*.md` in devcontainers. A superseded ADR is history; the superseding one wins.
- `src/<id>/NOTES.md` and `devcontainer-feature.json` (options, `mounts`, `postCreateCommand`) for each feature the project uses or may need.
- Commits that remove, rename, or move something (`refactor`, `remove`, `swap`) matter most: they create the legacy config to migrate.
- A local checkout showing `ahead`/dirty in the status line differs from what is published. Say so.

If an upstream change contradicts section 2, follow upstream and tell the user the skill is out of date.

## 2. Standard (snapshot, 2026-12-02)

```jsonc
{
    "name": "<project>",
    "image": "faangbait/workspaces:<tag>",
    "features": {
        // standard on every devcontainer; installs skills, the agent features below expose them
        // some devcontainers may have more skills
        "ghcr.io/faangbait/dnf-features/faangbait-skills:1": {
            "skills": "human-in-the-loop-runbook standardized-devcontainers intree-memory write-like-sage"
        },
        "ghcr.io/faangbait/dnf-features/claude:1": {        // agents: whichever the project uses
            // for python development, install astral plugins; for frontend, install playwright/chrome-devtools-mcp
            "pluginMarketplaces": "anthropics/claude-plugins-official astral-sh/agent-plugins",
            "plugins": "chrome-devtools-mcp@claude-plugins-official frontend-design@claude-plugins-official playwright@claude-plugins-official astral@astral-sh"
        }
    },
    // if the repository requires AWS resources, set the containerEnv and configure-aws-sso command
    "containerEnv": {
        "AWS_PROFILE": "power-developer"
    },
    "postCreateCommand": {
        "configure-aws-sso": "aws configure set --profile power-developer region us-east-1 && aws configure set --profile power-developer output json && aws configure set --profile power-developer sso_session limitless-sso && aws configure set --profile power-developer sso_account_id 133652389253 && aws configure set --profile power-developer sso_role_name PowerDeveloper && aws configure set --sso-session limitless-sso sso_start_url https://d-9067ee3c43.awsapps.com/start/# && aws configure set --sso-session limitless-sso sso_region us-east-1 && aws configure set --sso-session limitless-sso sso_registration_scopes sso:account:access"
    }
}
```

**Image.** Tags: `base`, `agents`, `python`, `django`, `devops` (baseline builds), plus `typescript`, `rust`, `golang` (language-specific builds). Images never inherit from each other. Use `image`, not `build`: agent state persists only when the image's post-create runs before the features', which does not hold for `build:` configs (ADR006). `base` has no agent state volume, so a project using agent features needs `agents` or a language image. The tag is mutable; a rebuild or recreate picks up a new image.

**Features.**
- Agent CLIs are features, not baked into images: `claude`, `codex`, `gemini`, `grok`, `opencode`. Nothing installs by default; each project lists the agents it wants. Options: `agentVersion` (empty pins the newest at build time), plus `pluginMarketplaces`, `plugins` (`plugin@marketplace`), and for claude `pluginScope`. Plugin installs are best-effort and never fail container creation.
- `faangbait-skills` is standard on every devcontainer. It downloads released skills from `faangbait/agent-skills` into `/usr/local/share/agent-skills/`; the `claude`, `codex`, `grok`, and `opencode` features link that directory into their agent at container creation, so feature order does not matter. `gemini` is not listed as a consumer; check its `NOTES.md` before promising skills there. The default list is `human-in-the-loop-runbook standardized-devcontainers intree-memory write-like-sage`; keep any other skills the project already lists. Option `skills`: space-separated `name` (newest release, baked at build time) or `name@X.Y.Z` (exact pin). Empty or `all` installs every released skill. Never list `oci-env`: it is baked into the image, `all` skips it, and naming it fails the build. An unknown skill or version fails the build. `human-in-the-loop-runbook` pages an external escalation endpoint via `curl` when an agent is stuck (`ESCALATION_WEBHOOK_URL` overrides it).
- `secure-containers` is the container engine to use. `docker-in-docker` (privileged) and `docker-outside-of-docker` (host socket) are root-equivalent on the host; flag them and ask why.
- Baked-in features: `terraform`, `kubectl-helm-minikube`, `aws-cli` (already in every image).
- Pin the major (`:1`). Releases auto-bump patch versions; the lock file pins them.

**Per project:** `name`, image tag, feature set and options, `containerEnv`, extra `mounts`, `customizations`, project `postCreateCommand`.

**Provided by the image; do not re-declare:** the `portable-agents` volume at `/var/llms` and `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `OPENCODE_CONFIG_DIR`; the `shell-env.d` volume; `remoteUser: vscode`; the image's post-create and post-attach scripts; the baked `oci-env` skill and `AGENTS.md`, which each agent feature links into place; per-language cache volumes.

## 3. Audit

List every deviation before editing. Check for:

| Finding | Action |
|---|---|
| Project declares extra items in `postCreateCommand`, extensions, customizations, etc. | Keep. Do not overwrite user's config unless specified as obsolete. Every container is different by design. |
| `build`, `dockerFile`, `dockerComposeFile`, or a non-`faangbait/workspaces` image | Ask. These usually encode project needs. Offer to keep, or move to a matching tag. |
| No image tag, or a tag not in the list | Ask which tag; never guess. |
| Agent CLIs installed by a project script, or the project relies on agents being in the image | Replace with agent features. |
| `postCreateCommand` running `rm /etc/ssh/ssh_config.d/99-devcontainer.conf` | Obsolete. Remove. |
| Project re-declares `portable-agents`, `/var/llms` env vars, or installs the aws CLI | Obsolete. Remove. |
| `faangbait-skills` feature missing | Add it with the default skill list. Without it, agent features have no shared skills to link. |
| `faangbait-skills` has empty `skills` or `all` | Ask. Replace with the explicit default list unless the user wants every released skill. |
| Skill name that has no release in `faangbait/agent-skills` | Fix the name or pin; the build fails on unknown skills. |
| Docker-in-Docker / Docker-outside-of-Docker | Flag; propose `secure-containers`. |
| Feature ID off by a typo, another registry path, or an unpinned major | Fix. |
| Feature pinned to an exact version (`:1.0.6`) | Ask before loosening to `:1`. |
| Repo has a committed `.claude/`, `.codex/`, `.grok/`, `.opencode/`, or `_agent/` and the matching agent feature (gemini uses `_agent/`) is added | Warn first. The feature mounts a per-container volume over that workspace path, which hides committed files there inside the container. |
| Lock file missing, or listing different features than `features` | Regenerate (section 4). |

Match the file's indentation and `.editorconfig`. The config is JSONC; keep existing comments. Create `.devcontainer/devcontainer.json` from the standard when none exists, asking for the tag and agents.

## 4. Lock file

Named `devcontainer-lock.json` beside `devcontainer.json` (`.devcontainer-lock.json` for `.devcontainer.json`).

- Never hand-write `version`, `resolved`, or `integrity`. A missing lock file beats a fabricated digest.
- Best practice: always delete the lock file before user rebuilds the container.
- Commit the lock file with the config change.

## 5. Finish

Report what changed, what was preserved, and what needs the user's decision. Config edits take effect only after a container rebuild; tell the user to rebuild rather than attempting it from inside the container (when `$container` is `oci-env`, also follow the `oci-env` skill). Do not edit the upstream repos.
