# juicer

A static site generator written in [sysl](https://sysl.sh): Markdown content, TOML configuration and
themes in, a finished site out.

Its documentation is at [juicer.build](https://juicer.build/). It replaces the Scala
[juicer](https://github.com/edadma/juicer); [the notes of 0.5.0](docs/releases/0.5.0.md) say what a site
has to change.

It is built on sysl's own packages: [markdown](https://github.com/sysl-lang/markdown),
[highlighter](https://github.com/sysl-lang/highlighter) and
[squiggly](https://github.com/sysl-lang/squiggly), the template language juicer's themes are written
in.

## Installing

```
brew install sysl-lang/tap/juicer
```

It is for macOS on Apple silicon and for Linux on arm64. The [installation
page](https://juicer.build/getting-started/installation/) has the other ways.

## Building

It needs sysl 0.22.0 or later, and libyaml, libuv 1.48, libwebp, libavif 1.0, Oniguruma and Little CMS or later
ones (`brew install libyaml libuv webp libavif oniguruma little-cms2`, or Debian's `libyaml-dev libuv1-dev
libwebp-dev libavif-dev libonig-dev liblcms2-dev`).

```
sysl build .
sysl test .
```

## Use

A site is a directory with a `site.toml`, Markdown in `content/` and templates in `layouts/`, or a theme
in `themes/` that has them. The smallest:

```
site.toml                       title = "My site"
content/_index.md               # Hello
layouts/_default/folder.html    <title>{{ .site.title }}</title>{{ .content }}
```

`folder.html` lays out the index of a directory, `_index.md`, and `file.html` any other page.

```
juicer build -s <site>
```

This writes the site to its `public` directory, or to the one that `-d` names. `-D` includes drafts and
`-F` pages dated in the future; `-v` says what was found. One setting is worth knowing at first:
`baseURL` is where the site will be served from.

A link from one page to another may name its Markdown file, `[Types](../reference/types.md#numbers)`, so
that it works in the repository as well as on the site. A link that leads to nothing in the site is
a warning that names the file and the line.

Images and other files beside a page are published at the address of its section, `content/trip/map.png`
at `/trip/map.png`, if any page in their directory is. Templates list them from `.page.assets`.

Style sheets and scripts are built by [`sass`](https://sass-lang.com/dart-sass/) and
[`esbuild`](https://esbuild.github.io), which have to be on the `PATH`:

```
[assets]
enabled     = true
fingerprint = true
sass    = [{ input = "src/site.scss", output = "/css/site.css", minify = true }]
esbuild = [{ input = "src/main.js", output = "/js/main.js", minify = true }]
copy    = [{ input = "src/logo.svg", output = "/logo.svg" }]
```

`{{ relURL (asset 'site.css') }}` in a template is then the address of the first, with its fingerprint. An `input` is
looked for in the site and then in its themes.

Images are copied at smaller sizes when a template asks for them:

```
[images]
enabled = true
widths  = [480, 960, 1600]
formats = ["webp", "original"]          also "avif", "jpeg" and "png"
quality = 78
```

`{{ srcset 'photo.jpg' 'webp' }}` is what goes into a `srcset`, `imageVariants` has every copy and
`imageDims` the size. A bare name is of a file beside the page, or at the top of the site. The copies are kept in `juicer-images` in
the destination and made once; the next build that succeeds removes those that nothing uses any more.

Copies are in sRGB, whatever colours the image is in, so a phone's Display P3 photo keeps its colours in them. An
image whose colours cannot be converted, such as an HDR one or a CMYK one with a profile, is used as it is, with
a warning.

A site in several languages has the pages of each in a directory of the content:

```
languages             = ["en", "fr"]    pages in content/en and content/fr
defaultLanguageInRoot = true            English at /guide/, French at /fr/guide/

[languageSettings.fr]                   what French pages see in place of the site's own settings
title = "Mon site"
```

A link is to the page in the language it is written in, and to the default language's where there is no
such page. `i18n`, `relLangURL` and `absLangURL` go by the page's language unless they are given another.

Beside the pages a build writes `sitemap.xml`, `robots.txt`, `search.json`, an Atom feed of the site in `feed.xml`
and one for each section that has pages, and `404.html` where there is a layout `404`. With a table
`[podcast]` in `site.toml` it writes `podcast.xml` too, the RSS 2.0 feed that Apple Podcasts and the other
directories of podcasts ask for. `feeds = false` and
`robots = false` in `site.toml` leave those out, `disallow` lists paths for `robots.txt`, and `noindex = true`
asks crawlers to leave the whole site alone. In a page's front matter, `noindex: true` keeps it out of the
sitemap, and `aliases: [/old-address/]` makes redirects to it. A file of the site's own at one of these
places, such as `static/robots.txt`, is used instead.

A mistake in the site is reported as `juicer: <file>:<line>: <message>`, and the site that was built
before it is left as it was. Files that a page or a static file no longer accounts for are removed. What
juicer did not write is never removed: it keeps the list of its own files in `.juicer-files`, in the
destination. A destination that is, or holds, the site or one of the directories it is read from is
refused.

```
juicer serve -s <site>
```

This builds the site in the same way and serves it at `http://localhost:8080/`, until Ctrl-C. When a file of the
site or of its themes changes, it builds the site again and the pages that are open reload. If the
build fails, they go on showing the last good site, with the error over it. The script that does this
is only in what is served, never in the files that are written.

- `-p` chooses another port. `-D` and `-F` are as for `build`.
- Where `baseURL` has a path, the site is served under it, and `/` leads there. Links that are written with
  the whole `baseURL`, as `absURL` writes them, lead to the published site; `-b http://localhost:8080` has them
  lead to this one, and the files that are written then have that address too.
- Only programs on the same machine can reach it, unless `--host` says otherwise: `--host 0.0.0.0` is every
  address of the machine. A browser is answered if it asks for an IP address, for `localhost`, or for the name
  given to `--host`, and refused by any other name, so that another website cannot read yours.

```
juicer theme add <git-url> -s <site>
juicer theme upgrade [<name>] -s <site>
```

`theme add` fetches a theme with `git` into the site's `themes` directory, under the repository's name or
the one that `--name` gives. `--ref` picks a branch, tag or commit, and `--subdir` a directory of the
repository that is the theme. Name the theme in `site.toml` to use it: `theme = "<name>"`. The themes
that it inherits have to be added too, and it says which are missing. `theme upgrade` fetches a theme
again from where it came from, or every installed theme if none is named.

`juicer config -s <site>` prints a site's settings, and `juicer <command> --help` each command's options.

## Themes, demos and documentation

The official themes are in `themes/`; `docs/` is juicer's own site, with a demo of each theme in
`docs/demos/`. `juicer serve -s docs` shows the documentation, and `juicer serve -s docs/demos/juicerblog`
a demo. `bin/build-site.sh` builds all of juicer.build, the demos included, into
`_site` and checks its links, as every push does; a release publishes it, and `.github/workflows/site.yml` says
how to correct a page between releases.

## License

ISC. See [LICENSE](LICENSE). What juicer holds of other people's work, and is linked with, is in
[THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt).
