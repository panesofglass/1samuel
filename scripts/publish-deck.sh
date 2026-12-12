#!/usr/bin/env bash
# Build the figures and deck, then force-push the site to the gh-pages branch.
# Usage: scripts/publish-deck.sh [remote]   (default remote: origin)
# Works in git-bash on Windows and in any POSIX shell.
set -euo pipefail

root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
remote=${1:-origin}
site="$root/.gh-pages-build"

bash "$root/scripts/build-deck.sh"

echo "==> Stage site"
rm -rf "$site"
mkdir -p "$site"
cd "$root/deck"
cp slides.html deck.css "$site"/
cp slides.html "$site/index.html"
cp -r vendor figures "$site"/
cp .nojekyll "$site"/
find "$site/figures" -type f ! -name '*.svg' ! -name '*.jpg' ! -name '*.png' -delete

test -f "$site/slides.html"
test -f "$site/index.html"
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
