#!/usr/bin/env bash
# Makes one ZIP per skill in dist/, ready to upload on claude.ai (Customize > Skills > Upload a skill).
# Run from the kit folder: bash scripts/package-for-claude-ai.sh
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist
mkdir dist
for dir in plugins/study-site-kit/skills/*/; do
  name="$(basename "$dir")"
  (cd plugins/study-site-kit/skills && zip -qr "../../../dist/$name.zip" "$name" -x '*/__pycache__/*')
  echo "dist/$name.zip"
done
