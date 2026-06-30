#!/usr/bin/env bash
set -euo pipefail

USER_NAME="${1:-}"
REPO_NAME="${2:-acl-data-frontier-tutorial}"

if [[ -z "$USER_NAME" ]]; then
  echo "Usage: ./scripts/publish_to_github.sh <github-user> [repo-name]" >&2
  exit 2
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "This folder is not a git repository: $ROOT_DIR" >&2
  exit 1
fi

if command -v gh >/dev/null 2>&1 && gh auth status >/dev/null 2>&1; then
  if ! gh repo view "$USER_NAME/$REPO_NAME" >/dev/null 2>&1; then
    gh repo create "$USER_NAME/$REPO_NAME" --public --source=. --remote=origin --push
  fi
fi

if ! git remote get-url origin >/dev/null 2>&1; then
  git remote add origin "https://github.com/$USER_NAME/$REPO_NAME.git"
fi

git branch -M main
git push -u origin main

cat <<EOF

Pushed site repository.

Enable GitHub Pages here:
https://github.com/$USER_NAME/$REPO_NAME/settings/pages

Use:
  Source: Deploy from a branch
  Branch: main
  Folder: / root

Expected site URL:
https://$USER_NAME.github.io/$REPO_NAME/
EOF

