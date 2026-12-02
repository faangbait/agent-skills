#!/usr/bin/env bash
# Summarize recent upstream changes to the repos that build faangbait devcontainers.
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: recent-changes.sh [--limit N]

Prints, for faangbait/devcontainers (images) and faangbait/dnf-features (features):
  - checkout state (ahead/behind/dirty, so you know if it matches what is published)
  - the last N commits with changed files (default 25; bot "Automated" commits excluded)
  - devcontainers: image targets from the Makefile and ADR titles + status
  - dnf-features: current feature ids and versions

Checkouts are read from $DEVCONTAINERS_REPO (default /workspaces/devcontainers) and
$DNF_FEATURES_REPO (default /workspaces/dnf-features). If a path is missing, a shallow
clone of https://github.com/faangbait/<repo> is made in a temp dir. Output goes to stdout;
warnings go to stderr. A repo that cannot be read is skipped (exit status stays 0).
USAGE
}

limit=25
while [ $# -gt 0 ]; do
  case "$1" in
    --limit) limit="${2:?--limit needs a number}"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown argument: $1 (see --help)" >&2; exit 2 ;;
  esac
done
case "$limit" in ''|*[!0-9]*) echo "--limit must be a positive integer, got '$limit'" >&2; exit 2 ;; esac

tmp=""
trap '[ -z "$tmp" ] || rm -rf "$tmp"' EXIT

resolve() { # name, preferred path -> prints a usable checkout path, or nothing
  local name="$1" path="$2"
  if git -C "$path" rev-parse --git-dir >/dev/null 2>&1; then echo "$path"; return; fi
  [ -n "$tmp" ] || tmp="$(mktemp -d)"
  if git clone --quiet --depth 200 "https://github.com/faangbait/$name.git" "$tmp/$name" 2>/dev/null; then
    echo "$tmp/$name"
  else
    echo "WARN: no checkout at $path and clone of faangbait/$name failed; skipping" >&2
  fi
}

log() { # dir, extra git-log args...
  local dir="$1"; shift
  git -C "$dir" log -n "$limit" --date=short --format='--- %h %ad %s' --name-only "$@"
}

dc="$(resolve devcontainers "${DEVCONTAINERS_REPO:-/workspaces/devcontainers}")"
if [ -n "$dc" ]; then
  echo "##### devcontainers ($dc) #####"
  git -C "$dc" status -sb | head -1
  echo; echo "## Image targets (Makefile)"
  grep -E '^(TARGETS|FULL_TARGETS)\b' "$dc/Makefile" || echo "(Makefile targets not found)"
  echo; echo "## ADRs"
  for f in "$dc"/docs/ADR*.md; do
    [ -e "$f" ] || continue
    printf '%s: %s | %s\n' "$(basename "$f")" "$(sed -n '1s/^# *//p' "$f")" \
      "$(grep -m1 -A2 '^## Status' "$f" | tail -n +2 | grep -v '^$' | head -1 || true)"
  done
  echo; echo "## Last $limit commits"
  log "$dc"
fi

echo
df="$(resolve dnf-features "${DNF_FEATURES_REPO:-/workspaces/dnf-features}")"
if [ -n "$df" ]; then
  echo "##### dnf-features ($df) #####"
  git -C "$df" status -sb | head -1
  echo; echo "## Features (id version)"
  for f in "$df"/src/*/devcontainer-feature.json; do
    [ -e "$f" ] || continue
    printf '%s %s\n' "$(sed -n 's/^ *"id": *"\([^"]*\)".*/\1/p' "$f" | head -1)" \
      "$(sed -n 's/^ *"version": *"\([0-9][^"]*\)".*/\1/p' "$f" | head -1)"
  done
  echo; echo "## Last $limit commits (bot 'Automated' commits excluded)"
  log "$df" --invert-grep --grep='^Automated'
fi
