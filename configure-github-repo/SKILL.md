---
name: configure-github-repo
description: Apply or audit the standard GitHub repository settings - enabled features, merge and squash behavior, auto-merge, head branch deletion, Actions approval permissions, dependency graph and Dependabot, and the CLAUDE_CODE_OAUTH_TOKEN Actions secret. Use when the user asks to configure, set up, harden, standardize, or check a GitHub repo or its settings, has just created or forked a repo and wants it ready, or mentions any of these settings (e.g. "turn on Dependabot", "disable rebase merging", "why can't Actions open a PR here"), even if they don't say "settings". Not for branch protection rules, rulesets, or writing workflow files.
compatibility: gh (logged in with admin access to the repository) and jq
---

# Configure a GitHub repository

`scripts/configure.sh` compares a repository with the standard below and applies the differences. Use it instead of hand-writing `gh api` calls: it handles the settings that live in different APIs, and it reads everything back afterwards, because GitHub can accept a write and silently not keep it.

## The standard

**Settings → General**
- Features: Issues, Sponsorships, Preserve this Repository\*, Pull Requests
- Allow merge commits and squash merging, both with default commit message "Pull request title"; rebase merging disabled
- Always suggest updating pull request branches
- Allow auto-merge
- Automatically delete head branches
- Auto-close issues with merged linked pull requests\*

**Settings → Actions → General**
- Require approval for all external contributors
- Allow GitHub Actions to create and approve pull requests

**Settings → Advanced Security**
- Dependency graph, Dependabot alerts, Dependabot security updates: on
- Grouped security updates\*: on

**Settings → Secrets and variables → Actions**
- `CLAUDE_CODE_OAUTH_TOKEN` must be populated

\* No API. The user sets these by hand (section 4).

Private repositories have a different fork approval setting. For them, `fork_pr_approval` is `true` when fork pull request workflows need approval or don't run at all.

## 1. Identify the repository

Pass it explicitly as `OWNER/REPO`. Take it from what the user named, or from `git remote -v`. If there are several candidates, such as a fork with an `upstream` remote, ask which one: these writes change how everyone on that repository works.

## 2. Check

```bash
scripts/configure.sh OWNER/REPO
```

This only reads. `--help` explains the status column and exit codes. Exit 1 just means something differs.

If `gh` is not logged in, ask the user to run `gh auth login` in their terminal. A classic token needs the `repo` scope; a fine-grained one needs Administration (read and write) and Secrets (read).

## 3. Apply

If the user asked only to check or audit, report and stop. If they asked to configure the repository, that covers the standard, so apply it:

```bash
scripts/configure.sh OWNER/REPO --apply
```

To skip or change one setting at the user's request, don't run `--apply`, which writes every difference. Make the individual `gh api` calls for the others, taking endpoints and values from the script.

For each `FAILED` or `UNKNOWN` row, read the error and tell the user the cause. Do not retry blindly or loosen something else to get it through. Usual causes:

| Symptom | Likely cause |
|---|---|
| `allow_auto_merge` stays false, no error | Private repository on a plan without auto-merge |
| HTTP 409 on Actions workflow permissions | Organization or enterprise policy; an org owner has to allow it first |
| HTTP 422 on merge settings | A ruleset or branch protection conflicts, e.g. required linear history forbids merge commits |
| Dependabot writes refused | Disabled by an organization security configuration |

## 4. Finish the parts the script cannot do

**Secret.** On `MISSING`, have the user create the token and store it themselves, in their own terminal:

```bash
claude setup-token                                          # prints a long-lived token
gh secret set CLAUDE_CODE_OAUTH_TOKEN --repo OWNER/REPO     # paste it at the prompt
```

The token is a credential for their account, so it should never pass through the conversation. Don't ask them to paste it to you, and don't copy one from this environment's variables or credential files into the repository. Both commands belong in a separate terminal, not a `!` command, because `gh secret set` takes the value from an interactive prompt. Run the check again afterwards. It can confirm the secret exists, not that the token works.

**Manual settings.** Give the user `https://github.com/OWNER/REPO/settings` and these, as things to verify, since their current state cannot be read:

- General → Features: **Preserve this repository**, if GitHub shows it for this repository
- General → Issues: **Auto-close issues with merged linked pull requests**
- Advanced Security → Dependabot: **Grouped security updates**

## 5. Report

State what changed (old → new), what failed and why, and what is left for the user. Never say the repository is fully configured while the manual items or the secret are outstanding.

Enabling Sponsorships only shows a Sponsor button once the default branch has a `.github/FUNDING.yml`. If it has none, mention that; don't invent a sponsor handle.
