#!/bin/sh
# Print juicer's version, as sysl.hocon has it.
set -eu

version=$(sed -n 's/^ *version *= *"\([^"]*\)".*/\1/p' "$(dirname "$0")/../sysl.hocon" | head -n 1)

[ -n "$version" ] || { echo "$0: sysl.hocon has no version" >&2; exit 1; }
echo "$version"
