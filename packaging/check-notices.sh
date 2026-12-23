#!/bin/sh
# Check that THIRD-PARTY-NOTICES.txt is about the packages juicer is built from: its list names each of
# them, at the version that is used, and no other. It fails when a dependency changes, so that someone
# looks at whether the new version carries anything new and then changes the list.
set -eu

cd "$(dirname "$0")/.."

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

sysl deps . | sed -n 's|^github.com/\([^ ]*\) *\([0-9][^ ]*\).*|\1 \2|p' | sort > "$work/used"
sed -n 's|^  \(sysl-lang/[^ ]*\) *\([0-9][^ ]*\)$|\1 \2|p' THIRD-PARTY-NOTICES.txt | sort > "$work/named"

[ -s "$work/used" ] || { echo "$0: 'sysl deps' named no packages" >&2; exit 1; }

if ! diff "$work/named" "$work/used"; then
  echo "$0: the packages in THIRD-PARTY-NOTICES.txt (<) are not those in use (>)" >&2
  exit 1
fi
