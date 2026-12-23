#!/bin/sh
# Pack the juicer that `sysl build .` left at the top of the repository.
#
#   packaging/package.sh <platform> <directory>      platform: macos-arm64 or linux-arm64
#
# The archive holds one directory, laid out as a prefix, so its contents can be put in /usr/local as
# they are:
#
#   bin/juicer
#   share/juicer/themes/         every official theme, as in this version's repository
#   share/doc/juicer/            LICENSE and THIRD-PARTY-NOTICES.txt
set -eu

[ $# -eq 2 ] || { echo "usage: $0 <platform> <directory>" >&2; exit 2; }

root=$(cd "$(dirname "$0")/.." && pwd)
name=juicer-$("$root/packaging/version.sh")-$1
mkdir -p "$2"
out=$(cd "$2" && pwd)

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

tree=$work/$name
mkdir -p "$tree/bin" "$tree/share/juicer" "$tree/share/doc/juicer"
install -m 755 "$root/juicer" "$tree/bin/juicer"
install -m 644 "$root/LICENSE" "$root/THIRD-PARTY-NOTICES.txt" "$tree/share/doc/juicer/"

# From git's list and not from the directory, so that nothing left lying there is shipped.
(cd "$root" && git ls-files -z themes) | (cd "$root" && xargs -0 tar -cf - ) | tar -xf - -C "$tree/share/juicer"
chmod -R u=rwX,go=rX "$tree"
chmod 755 "$tree/bin/juicer"

# COPYFILE_DISABLE keeps macOS's extended attributes out, which other systems unpack as files.
COPYFILE_DISABLE=1 tar -czf "$out/$name.tar.gz" -C "$work" "$name"
echo "$out/$name.tar.gz"
