#!/bin/sh
# Write the files of a release that are made from its packages: SHA256SUMS and juicer.rb, the formula.
#
#   packaging/release-files.sh <directory with the packages>
set -eu

[ $# -eq 1 ] || { echo "usage: $0 <directory>" >&2; exit 2; }

here=$(cd "$(dirname "$0")" && pwd)
cd "$1"

"$here/brew-formula.sh" "$("$here/version.sh")" --from . -o juicer.rb
shasum -a 256 juicer-*.tar.gz > SHA256SUMS
cat SHA256SUMS
