#!/usr/bin/env bash
set -euo pipefail

echo "=========================================="
echo "Developer Ecosystem System Check"
echo "=========================================="
echo "Date & Time : $(date)"
echo "User        : $(whoami)"
echo "Current Dir : $(pwd)"
echo "Shell       : $BASH_VERSION"

echo ""
echo "--- Git Status ---"
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  git status -s
  git branch --show-current
else
  echo "Not inside a Git repository."
fi

echo ""
echo "--- Python & Git Versions ---"
python --version 2>/dev/null || python3 --version 2>/dev/null || echo "Python not found"
git --version
