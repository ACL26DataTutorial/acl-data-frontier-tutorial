#!/usr/bin/env bash
set -euo pipefail

PPTX="/Users/apeters/Documents/acl26_tutorial_deck/codex_ppt_acl26_tutorial/codex_ppt_acl26_tutorial.pptx"
TAG="${1:-v1.0}"
TITLE="${2:-ACL Tutorial Deck}"

if [[ ! -f "$PPTX" ]]; then
  echo "PPTX not found: $PPTX" >&2
  exit 1
fi

if ! command -v gh >/dev/null 2>&1; then
  echo "GitHub CLI is required: https://cli.github.com/" >&2
  exit 1
fi

if ! gh auth status >/dev/null 2>&1; then
  echo "Run 'gh auth login' first." >&2
  exit 1
fi

if gh release view "$TAG" >/dev/null 2>&1; then
  gh release upload "$TAG" "$PPTX" --clobber
else
  gh release create "$TAG" "$PPTX" \
    --title "$TITLE" \
    --notes "Full PPTX deck for The Data Frontier for Large Language Models ACL tutorial."
fi

echo "Uploaded PPTX to GitHub release $TAG."

