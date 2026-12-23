#!/bin/sh
# Print the Homebrew formula of a version, made from packaging/homebrew/juicer.rb.
#
#   packaging/brew-formula.sh 0.5.0                      from the packages of the published release
#   packaging/brew-formula.sh 0.5.0 --from dist          from packages in a directory
#   packaging/brew-formula.sh 0.5.0 -o juicer.rb         to a file
#
# `--url` is where the formula is to say the packages are, if not at the GitHub release. The result
# goes to Formula/juicer.rb in sysl-lang/homebrew-tap.
set -eu

usage() { echo "usage: $0 <version> [--from <directory>] [--url <address>] [-o <file>]" >&2; exit 2; }

[ $# -ge 1 ] || usage
version=$1
shift

from=
out=
release=https://github.com/sysl-lang/juicer/releases/download/v$version
url=$release

while [ $# -gt 0 ]; do
  [ $# -ge 2 ] || usage
  case $1 in
    --from) from=$2 ;;
    --url) url=$2 ;;
    -o) out=$2 ;;
    *) usage ;;
  esac
  shift 2
done

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

# The checksum of one package, which has to be there whole.
sum_of() {
  file=juicer-$version-$1.tar.gz
  if [ -n "$from" ]; then
    cp "$from/$file" "$work/$file"
  else
    curl -fsSL --retry 3 -o "$work/$file" "$release/$file"
  fi
  gzip -t "$work/$file"
  shasum -a 256 "$work/$file" | cut -d' ' -f1
}

macos=$(sum_of macos-arm64)
linux=$(sum_of linux-arm64)

sed -e "s|REPLACE_VERSION|$version|g" -e "s|REPLACE_URL|$url|" \
    -e "s|REPLACE_MACOS_ARM64|$macos|" -e "s|REPLACE_LINUX_ARM64|$linux|" \
    "$(dirname "$0")/homebrew/juicer.rb" > "$work/juicer.rb"

! grep -n REPLACE_ "$work/juicer.rb" >&2 || { echo "$0: the formula is not filled in" >&2; exit 1; }

if [ -n "$out" ]; then cp "$work/juicer.rb" "$out"; else cat "$work/juicer.rb"; fi
