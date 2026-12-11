#!/usr/bin/env bash
# Publish Zoo Escape to https://github.com/saramaps/zoo-escape
# Run it from anywhere:  bash publish.sh "optional commit message"
set -e

cd "$(dirname "$0")"
REPO="https://github.com/saramaps/zoo-escape.git"
MSG="${1:-Update Zoo Escape}"

[ -d .git ] || git init
git branch -M main

if git remote get-url origin >/dev/null 2>&1; then
  git remote set-url origin "$REPO"
else
  git remote add origin "$REPO"
fi

git add .
git commit -m "$MSG" || echo "Nothing new to commit."
git push -u origin main

echo
echo "Done! Your game will be live in a minute or two at:"
echo "https://saramaps.github.io/zoo-escape/"
