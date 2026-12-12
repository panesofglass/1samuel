#!/usr/bin/env bash
# Build the deck and force-push it to the gh-pages orphan branch.
# Usage: scripts/publish-deck.sh [remote]   (default remote: origin)
set -euo pipefail

root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
remote=${1:-origin}
site="$root/.gh-pages-build"

echo "==> Build and test"
cd "$root/deck"
python build_deck.py
python -m unittest -q test_deck

echo "==> Stage site"
rm -rf "$site"
mkdir -p "$site"
cp slides.html deck.css "$site"/
cp -r vendor figures "$site"/
cp .nojekyll "$site"/
find "$site/figures" -type f ! -name '*.svg' ! -name '*.jpg' ! -name '*.png' -delete

test -f "$site/slides.html"
test -f "$site/vendor/reveal/reveal.js"

echo "==> Commit orphan branch"
cd "$site"
git init -q
git config core.autocrlf false
git checkout -q --orphan gh-pages
git add -A
git commit -q -m "Publish deck $(date -u +%Y-%m-%dT%H:%M:%SZ)"

if git -C "$root" remote get-url "$remote" >/dev/null 2>&1; then
  url=$(git -C "$root" remote get-url "$remote")
  echo "==> Push to $remote ($url)"
  git push --force "$url" gh-pages
else
  echo "==> No '$remote' remote. Writing gh-pages branch into $root"
  git push --force "$root" gh-pages
fi

echo "==> Done. Serve locally with: python -m http.server -d $site 8000"
