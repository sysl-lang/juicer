#!/bin/sh
# Check that a tag can be released: it is the version in sysl.hocon and in the documentation's
# settings, and it has release notes.
#
#   packaging/check-release.sh v0.5.0
set -eu

[ $# -eq 1 ] || { echo "usage: $0 <tag>" >&2; exit 2; }

cd "$(dirname "$0")/.."

tag=$1
version=$(packaging/version.sh)
failed=0

complain() { echo "$0: $1" >&2; failed=1; }

[ "$tag" = "v$version" ] || complain "the tag is $tag, and sysl.hocon has version $version"
grep -q "^version = \"v$version\"" docs/site.toml || complain "docs/site.toml does not show v$version"
[ -s "docs/releases/$version.md" ] || complain "there are no notes in docs/releases/$version.md"

for page in docs/content/*/getting-started/deploy-gh-pages.md; do
  grep -q "JUICER_VERSION: $version\$" "$page" || complain "$page does not install $version"
done

exit "$failed"
