#!/usr/bin/env bash
# Rebuild the full manuscript from the chapter files.
# Usage: tools/build.sh [docx|epub|md]   (default: docx)
set -euo pipefail
cd "$(dirname "$0")/.."
fmt="${1:-docx}"
mkdir -p exports
out="exports/The_New_Communion.$fmt"
# Join chapters with blank lines so headings stay separate.
for f in manuscript/*.md; do cat "$f"; printf '\n\n'; done > exports/.combined.md
if [ "$fmt" = epub ]; then
  rm -f exports/.combined.md
  python3 -I tools/make_epub.py
  exit 0
fi
case "$fmt" in
  md)   mv exports/.combined.md "$out" ;;
  docx|epub) pandoc exports/.combined.md -f markdown-smart -o "$out"; rm exports/.combined.md ;;
  *) echo "unknown format: $fmt" >&2; exit 1 ;;
esac
wc -w manuscript/*.md | tail -1
echo "built $out"
