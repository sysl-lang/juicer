#!/bin/sh
# Try an installed juicer, as someone does who has just installed it.
#
#   packaging/smoke.sh <prefix>           a directory with bin/juicer and share/juicer
#   packaging/smoke.sh <file>.tar.gz      a package, which is unpacked first
#
# It builds a site with each of the themes that came with it, one that has something for every library
# juicer links, and serves that one. It needs curl, and writes only to a temporary directory.
set -eu

[ $# -eq 1 ] || { echo "usage: $0 <prefix or package>" >&2; exit 2; }

want=$("$(dirname "$0")/version.sh")
work=$(mktemp -d)
server=

finish() {
  if [ -n "$server" ]; then
    kill "$server" 2>/dev/null || true
    wait "$server" 2>/dev/null || true
  fi
  rm -rf "$work"
}
trap finish EXIT

fail() { echo "smoke: $1" >&2; exit 1; }

case $1 in
  *.tar.gz)
    mkdir "$work/package"
    tar -xzf "$1" -C "$work/package"
    prefix=$(echo "$work"/package/*) ;;
  *) prefix=$1 ;;
esac

juicer=$prefix/bin/juicer
themes=$prefix/share/juicer/themes

said=$("$juicer" --version)
[ "$said" = "Juicer Site Generator v$want" ] || fail "--version says '$said', which is not $want"

for file in LICENSE THIRD-PARTY-NOTICES.txt; do
  [ -s "$prefix/share/doc/juicer/$file" ] || fail "$file is not in share/doc/juicer"
done

# Each theme, copied into a site with the ones it inherits, as the installation page says to.
count=0
for dir in "$themes"/*/; do
  theme=$(basename "$dir")
  [ "$theme" != juicercommon ] || continue

  site=$work/$theme
  mkdir -p "$site/content" "$site/themes"
  cp -R "$themes/juicercommon" "$themes/$theme" "$site/themes/"
  [ "$theme" != juicerapi ] || cp -R "$themes/juicerdocs" "$site/themes/"
  printf 'title = "Probe"\ntheme = "%s"\n' "$theme" > "$site/site.toml"
  printf -- '---\ntitle: Home\n---\n\nHello from **juicer**.\n' > "$site/content/_index.md"

  "$juicer" build -s "$site" > "$work/log" 2>&1 || { cat "$work/log"; fail "no site with $theme"; }
  ! grep -q 'is not installed' "$work/log" || { cat "$work/log"; fail "$theme lacks a theme it inherits"; }
  grep -q '<html' "$site/public/index.html" || fail "$theme made no page"
  count=$((count + 1))
done
[ "$count" -ge 12 ] || fail "only $count themes in $themes"

# libyaml reads the front matter, Oniguruma finds the colours of the code, and libwebp, libavif and
# Little CMS have a part in the copies of the picture.
site=$work/libraries
mkdir -p "$site/content" "$site/layouts/_default"
cp "$themes/juicerdocs/static/juicer-logo.png" "$site/content/logo.png"
printf 'title = "Probe"\n\n[images]\nenabled = true\nwidths = [40]\nformats = ["webp", "avif", "original"]\n' > "$site/site.toml"
printf -- '---\ntitle: "Front matter"\n---\n\n```js\nconst answer = 42\n```\n' > "$site/content/_index.md"
cat > "$site/layouts/_default/folder.html" <<'PAGE'
<html><head><title>{{ .page.title }}</title></head><body>
<img srcset="{{ srcset 'logo.png' 'webp' }}"><img srcset="{{ srcset 'logo.png' 'avif' }}">
{{ .content }}
</body></html>
PAGE

"$juicer" build -s "$site" || fail "the site with pictures and code was not built"

page=$site/public/index.html
grep -q '<title>Front matter</title>' "$page" || fail "the front matter is not in the page"
grep -q '<span' "$page" || fail "the code has no colours"
for kind in webp avif png; do
  ls "$site"/public/juicer-images/*."$kind" > /dev/null || fail "there is no $kind copy of the picture"
done

# libuv watches the site while it is served.
port=${SMOKE_PORT:-18273}
"$juicer" serve -s "$site" -p "$port" > "$work/serve" 2>&1 &
server=$!

# Wait for a page that holds the given text, for ten seconds.
shows() {
  tries=0
  until curl -fsS "http://localhost:$port/" 2>/dev/null | grep -q "$1"; do
    tries=$((tries + 1))
    [ "$tries" -lt 50 ] || { cat "$work/serve"; return 1; }
    sleep 0.2
  done
}

shows 'Front matter' || fail "the site is not served"
printf -- '---\ntitle: "Second thoughts"\n---\n' > "$site/content/_index.md"
shows 'Second thoughts' || fail "a change is not seen while the site is served"

echo "smoke: juicer $want builds with $count themes, copies pictures, colours code and serves"
