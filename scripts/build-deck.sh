#!/usr/bin/env bash
# Build the figures and the deck, then run both test suites.
# Works in git-bash on Windows and in any POSIX shell.
set -euo pipefail

root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)

if command -v python >/dev/null 2>&1; then
  py=(python)
elif command -v py >/dev/null 2>&1; then
  py=(py -3)
else
  echo "error: no python on PATH" >&2
  exit 1
fi

echo "==> Build figures"
cd "$root/deck/figures/previews"
"${py[@]}" make_previews.py
"${py[@]}" -m unittest -q test_previews

echo "==> Build deck"
cd "$root/deck"
"${py[@]}" build_deck.py
"${py[@]}" -m unittest -q test_deck

echo "==> Built $root/deck/slides.html"
