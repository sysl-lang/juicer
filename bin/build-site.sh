#!/usr/bin/env bash
#
# Build all of juicer.build: the documentation, with the demo of each theme inside it, and check it.
#
#   bin/build-site.sh [OUT_DIR] [SITE_BASE_URL]
#
# Defaults: OUT_DIR=_site, SITE_BASE_URL=https://juicer.build/. JUICER names the program, if it is not the
# one on PATH. It needs sass, esbuild and Python 3.11.
#
# It fails if juicer warns of anything, since a warning here is a mistake in these pages, in a demo or in
# a theme; if a link, a picture, a style sheet or a script leads to nothing in what was built; or if a
# fragment names no place on its page; or if the podcast feed of a demo is not one that the directories take.

set -euo pipefail

mkdir -p "${1:-_site}"
out=$(cd "${1:-_site}" && pwd)
base=${2:-https://juicer.build/}

cd "$(dirname "$0")/.."

log=$(mktemp)
trap 'rm -f "$log"' EXIT

{
  echo "==> Building the documentation: docs -> $out (baseURL=$base)"
  "${JUICER:-juicer}" build -s docs -d "$out" -b "$base"
  bin/build-demos.sh "$out" "$base"
} 2>&1 | tee "$log"

failed=0

if grep -q 'warning:' "$log"; then
  echo "build-site: juicer has warnings:" >&2
  grep 'warning:' "$log" >&2
  failed=1
fi

python3 tools/check_links.py "$out" "$base" || failed=1
python3 tools/check_podcast.py "$out/themes/juicerpodcast/demo/podcast.xml" "$out" "$base" || failed=1

exit "$failed"
