#!/usr/bin/env bash
# Check, and optionally apply, the standard GitHub repository settings.
set -uo pipefail

usage() {
  cat <<'USAGE'
Usage: configure.sh OWNER/REPO [--apply]

Compares a github.com repository with the standard settings. Without --apply it only
reads. With --apply it writes the settings that differ, then reads them all again,
so the result shows what GitHub actually kept.

Status column:
  OK       already matches
  DIFF     differs (check mode)
  CHANGED  written and confirmed (--apply)
  FAILED   still differs after writing (--apply)
  UNKNOWN  could not be read
  MISSING  the required Actions secret does not exist (never written by this script)
  MANUAL   GitHub has no API for it; not checked

Exit status: 0 everything checkable matches; 1 something differs, failed, is unknown
or is missing; 2 usage error, or the repository cannot be administered.
USAGE
}

repo="" apply=0
for arg in "$@"; do
  case "$arg" in
    --apply) apply=1 ;;
    -h|--help) usage; exit 0 ;;
    -*) echo "Unknown option: $arg (see --help)" >&2; exit 2 ;;
    *) [ -z "$repo" ] || { echo "Only one repository per run" >&2; exit 2; }; repo="$arg" ;;
  esac
done
[[ "$repo" =~ ^[A-Za-z0-9-]+/[A-Za-z0-9._-]+$ ]] || { usage >&2; exit 2; }
for tool in gh jq; do
  command -v "$tool" >/dev/null || { echo "Missing required tool: $tool" >&2; exit 2; }
done

owner="${repo%/*}" name="${repo#*/}" base="repos/$repo"
secret=CLAUDE_CODE_OAUTH_TOKEN
errfile="$(mktemp)"
trap 'rm -f "$errfile"' EXIT

# get PATH: sets BODY. Returns 0 on success, 4 on HTTP 404, 1 on any other error.
get() {
  BODY="$(gh api "$1" 2>"$errfile")" && return 0
  grep -q 'HTTP 404' "$errfile" && return 4
  return 1
}

# send METHOD PATH [JSON]: reports a failure and carries on, so one refusal
# (an organization policy, a plan limit) does not block the other settings.
send() {
  local method="$1" path="$2" json="${3:-}" out
  if [ -n "$json" ]; then
    out="$(printf '%s' "$json" | gh api -X "$method" "$path" --input - 2>"$errfile")" && return 0
  else
    out="$(gh api -X "$method" "$path" 2>"$errfile")" && return 0
  fi
  printf 'ERROR %s %s: %s %s\n' "$method" "$path" "$(cat "$errfile")" "$out" >&2
}

# --- preflight --------------------------------------------------------------
get "$base" || { echo "Cannot read $repo: $(cat "$errfile")" >&2; exit 2; }
[ "$(jq -r '.permissions.admin' <<<"$BODY")" = true ] ||
  { echo "Admin access to $repo is required; this login does not have it." >&2; exit 2; }
[ "$(jq -r '.archived' <<<"$BODY")" != true ] ||
  { echo "$repo is archived; its settings are read-only." >&2; exit 2; }
private="$(jq -r '.private' <<<"$BODY")"

# --- desired state ----------------------------------------------------------
repo_keys=(has_issues has_pull_requests
  allow_merge_commit allow_squash_merge allow_rebase_merge
  merge_commit_title merge_commit_message
  squash_merge_commit_title squash_merge_commit_message
  allow_update_branch allow_auto_merge delete_branch_on_merge)
keys=("${repo_keys[@]}" sponsorships fork_pr_approval actions_can_approve_prs
  dependency_graph_and_alerts dependabot_security_updates)

declare -A want=(
  [has_issues]=true [has_pull_requests]=true
  [allow_merge_commit]=true [allow_squash_merge]=true [allow_rebase_merge]=false
  # GitHub's "Pull request title" default commit message is this title/body pair.
  [merge_commit_title]=PR_TITLE [merge_commit_message]=BLANK
  [squash_merge_commit_title]=PR_TITLE [squash_merge_commit_message]=BLANK
  [allow_update_branch]=true [allow_auto_merge]=true [delete_branch_on_merge]=true
  [sponsorships]=true [actions_can_approve_prs]=true
  [dependency_graph_and_alerts]=true [dependabot_security_updates]=true
)
if [ "$private" = true ]; then want[fork_pr_approval]=true
else want[fork_pr_approval]=all_external_contributors; fi

# --- read -------------------------------------------------------------------
declare -A have
repo_id="" private_fork_json=""

read_state() {
  local k rc
  for k in "${keys[@]}"; do have[$k]=unknown; done

  if get "$base"; then
    for k in "${repo_keys[@]}"; do
      have[$k]="$(jq -r --arg k "$k" 'if .[$k] == null then "unknown" else .[$k] end' <<<"$BODY")"
    done
  fi

  if BODY="$(gh api graphql -f owner="$owner" -f name="$name" -f query='
      query($owner:String!,$name:String!){repository(owner:$owner,name:$name){id hasSponsorshipsEnabled}}' 2>"$errfile")"; then
    repo_id="$(jq -r '.data.repository.id' <<<"$BODY")"
    have[sponsorships]="$(jq -r '.data.repository.hasSponsorshipsEnabled' <<<"$BODY")"
  fi

  # Public and private repositories have different fork pull request settings.
  if [ "$private" = true ]; then
    if get "$base/actions/permissions/fork-pr-workflows-private-repos"; then
      private_fork_json="$BODY"
      if [ "$(jq -r '.run_workflows_from_fork_pull_requests' <<<"$BODY")" = false ]; then
        have[fork_pr_approval]=true # no fork workflows run at all, which is stricter
      else
        have[fork_pr_approval]="$(jq -r '.require_approval_for_fork_pr_workflows' <<<"$BODY")"
      fi
    fi
  elif get "$base/actions/permissions/fork-pr-contributor-approval"; then
    have[fork_pr_approval]="$(jq -r '.approval_policy' <<<"$BODY")"
  fi

  get "$base/actions/permissions/workflow" &&
    have[actions_can_approve_prs]="$(jq -r '.can_approve_pull_request_reviews' <<<"$BODY")"

  get "$base/vulnerability-alerts"; rc=$?
  case $rc in 0) have[dependency_graph_and_alerts]=true ;; 4) have[dependency_graph_and_alerts]=false ;; esac

  get "$base/automated-security-fixes"; rc=$?
  case $rc in
    0) have[dependabot_security_updates]="$(jq -r '.enabled' <<<"$BODY")" ;;
    4) have[dependabot_security_updates]=false ;;
  esac
}

differs() { [ "${have[$1]}" != "${want[$1]}" ]; }

# --- write ------------------------------------------------------------------
# patch_repo KEY...: one PATCH holding the listed keys, only if any of them differs.
patch_repo() {
  local k any=0 json='{}'
  for k in "$@"; do
    if differs "$k"; then any=1; fi
    json="$(jq -c --arg k "$k" --arg v "${want[$k]}" \
      '.[$k] = (if $v == "true" then true elif $v == "false" then false else $v end)' <<<"$json")"
  done
  [ $any = 0 ] || send PATCH "$base" "$json"
}

apply_state() {
  patch_repo has_issues
  patch_repo has_pull_requests
  # GitHub validates merge methods and commit message fields together.
  patch_repo allow_merge_commit allow_squash_merge allow_rebase_merge \
    merge_commit_title merge_commit_message squash_merge_commit_title squash_merge_commit_message
  patch_repo allow_update_branch
  patch_repo allow_auto_merge
  patch_repo delete_branch_on_merge

  if differs sponsorships && [ -n "$repo_id" ]; then
    gh api graphql -f id="$repo_id" -f query='
      mutation($id:ID!){updateRepository(input:{repositoryId:$id,hasSponsorshipsEnabled:true}){clientMutationId}}' \
      >/dev/null 2>"$errfile" || echo "ERROR enabling sponsorships: $(cat "$errfile")" >&2
  fi

  if differs fork_pr_approval; then
    if [ "$private" != true ]; then
      send PUT "$base/actions/permissions/fork-pr-contributor-approval" \
        '{"approval_policy":"all_external_contributors"}'
    elif [ -n "$private_fork_json" ]; then
      send PUT "$base/actions/permissions/fork-pr-workflows-private-repos" \
        "$(jq -c '.require_approval_for_fork_pr_workflows = true' <<<"$private_fork_json")"
    fi
  fi

  # Only this field is sent, so default_workflow_permissions stays as it is.
  differs actions_can_approve_prs &&
    send PUT "$base/actions/permissions/workflow" '{"can_approve_pull_request_reviews":true}'

  # Alerts (which also turn on the dependency graph) must precede security updates.
  differs dependency_graph_and_alerts && send PUT "$base/vulnerability-alerts"
  differs dependabot_security_updates && send PUT "$base/automated-security-fixes"
}

# --- run --------------------------------------------------------------------
read_state
declare -A before
for k in "${keys[@]}"; do before[$k]="${have[$k]}"; done

if [ $apply = 1 ]; then
  apply_state
  read_state
fi

status=0
row() { printf '%-8s %-30s %s\n' "$@"; }
visibility=public; [ "$private" = true ] && visibility=private
echo "Repository: $repo ($visibility)"

for k in "${keys[@]}"; do
  if [ "${have[$k]}" = unknown ]; then
    row UNKNOWN "$k" "want ${want[$k]}"; status=1
  elif differs "$k"; then
    label=DIFF; [ $apply = 1 ] && label=FAILED
    row $label "$k" "is ${have[$k]}, want ${want[$k]}"; status=1
  elif [ "${before[$k]}" != "${have[$k]}" ]; then
    row CHANGED "$k" "${before[$k]} -> ${have[$k]}"
  else
    row OK "$k" "${have[$k]}"
  fi
done

# Secret values are write-only in the API, so this confirms existence, not validity.
get "$base/actions/secrets/$secret"; rc=$?
if [ $rc = 0 ]; then
  row OK "$secret" "repository secret exists"
elif get "$base/actions/organization-secrets?per_page=100" &&
  jq -e --arg s "$secret" 'any(.secrets[]; .name == $s)' <<<"$BODY" >/dev/null; then
  row OK "$secret" "shared organization secret"
elif [ $rc = 4 ]; then
  row MISSING "$secret" "Actions secret not found"; status=1
else
  row UNKNOWN "$secret" "cannot read Actions secrets"; status=1
fi

row MANUAL preserve_this_repository "Settings > General > Features"
row MANUAL auto_close_linked_issues "Settings > General > Issues"
row MANUAL grouped_security_updates "Settings > Advanced Security > Dependabot"

exit $status
