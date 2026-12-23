---
title: Template syntax
summary: Squiggly cheatsheet — the moves you'll use on every page.
weight: 40
---

Squiggly is the template language juicer uses. It's Go-template-like. This page is the practical cheatsheet; the [full squiggly reference](https://github.com/sysl-lang/squiggly) covers everything else.

## Substitution

```squiggly
{{ .name }}              value at .name in the data context
{{ .page.title }}        nested
{{ .args[0] }}           list element by index (in shortcodes)
```

## Built-in functions

Juicer adds a few project-specific functions to squiggly's defaults.
Call them as expressions:

| Function                    | What |
|-----------------------------|------|
| `{{ relURL '/path' }}`      | Site-relative URL (`baseURL.path` prefix added if non-trivial) |
| `{{ absURL '/path' }}`      | Absolute URL (`baseURL.base + relURL`) |
| `{{ relLangURL lang '/path' }}` | Like `relURL`, but prefixed with `lang`'s URL segment (Hugo's `relLangURL`) — see [i18n](/concepts/i18n/) |
| `{{ absLangURL lang '/path' }}` | Like `absURL`, but prefixed with `lang`'s URL segment |
| `{{ markdownify s }}`       | Render a markdown string to HTML |
| `{{ inlinify s }}`          | Render a markdown string to HTML that fits inside a line, such as a summary in a `<span>` (see below) |
| `{{ unlink html }}`         | Replace each link in HTML with its text, for a card that is itself a link |
| `{{ plainify s }}`          | The words of a markdown string, without its markup; `htmlEscape` them in HTML |
| `{{ emojify s }}`           | Replace `:smile:` etc. with Unicode emoji |
| `{{ durationLong s }}`      | A length of time for readers, from `PT1H5M30S`, `1:05:30` or seconds: `1 h 5 min`, `42 min`, or `30 s` if it is under a minute. Any other text stays as it is |
| `{{ durationISO s }}`       | The same length in ISO 8601, such as `PT1H5M30S`, for structured data; empty for any other text |
| `{{ i18n lang 'key' }}`     | Look up an i18n string (falls back to default lang then literal key) |
| `{{ ogTags .page }}`        | Emit OpenGraph + Twitter card `<meta>` tags for a page record |
| `{{ imageDims '/path' }}`   | Read pixel dimensions of an on-disk image; returns `{width, height}` or empty map (see below) |
| `{{ imageVariants '/path' }}` | Generate resized + reformatted variants of an image; returns `{original, originalWidth, originalHeight, variants}` (see below) |
| `{{ srcset '/path' 'fmt' }}`  | One-liner: build the comma-separated `srcset` body for one variant format (see below) |

### `inlinify`, `unlink` and `plainify`

A summary is markdown, and may hold HTML. Where a page shows its own,
`markdownify` gives it paragraphs. In a list it has to fit inside a line,
and in a card that is a link it must not hold another link:

```squiggly
{{ for p <- .page.pages }}
  <li><a href="{{ p.url }}">{{ p.title }}</a> <span>{{ inlinify p.summary }}</span></li>
{{ end }}

<a class="card" href="{{ s.url }}">{{ unlink (inlinify s.summary) }}</a>

<meta name="description" content="{{ htmlEscape (plainify .page.summary) }}">
```

`inlinify` renders code, emphasis, strikethrough, links and images, and
keeps inline HTML. Paragraphs are joined by a space, and a line that
begins with `#`, `-` or `1.` is text. Quotation marks, `:smile:` and bare
addresses stay as they are written.

### `imageDims`

Reads the header of an image on disk and returns a map with `width` and
`height` (pixel ints). Useful for emitting `<img width=... height=...>`
so the browser can reserve space before the bytes arrive — eliminates
cumulative layout shift.

```squiggly
{{ d := imageDims '/img/hero.jpg' }}
{{ if d.width }}
  <img src="/img/hero.jpg" width="{{ d.width }}" height="{{ d.height }}" alt="" />
{{ else }}
  <img src="/img/hero.jpg" alt="" />
{{ end }}
```

A bare name (`hero.jpg`) is looked for beside the page first. Any path is
then looked for among what the site publishes, its own files and its
themes', and last from the top of the site's directory. Absolute URLs
(`http://…`) are not fetched.

Returns an empty map when the file is missing, unreadable, or in a
format the header parser does not understand. Recognized formats:
**PNG, JPEG (baseline + progressive), GIF87a/89a, WebP** (VP8 / VP8L /
VP8X) and **AVIF**.

Per-build cache: each unique path is read once even if a shortcode
fires across hundreds of pages.

### `imageVariants` and `srcset`

Opt-in build-time image-variant generation. With an `[images]` block in
`site.toml`, juicer will resize and reformat source images into a
`<picture>`-ready variant set:

```toml
[images]
enabled  = true
widths   = [320, 640, 960, 1280]
formats  = ["webp", "original"]   # most-modern first; original is a passthrough
quality  = 80
cacheDir = "juicer-images"
```

`imageVariants` returns the full structured shape — useful when a theme
emits its own `<picture>` markup:

```squiggly
{{ v := imageVariants '/img/hero.jpg' }}
{{ if v.variants }}
  <picture>
    {{ for src <- v.variants }}
      {{ if src.mime and src.format != 'original' }}
        <source srcset="{{ src.url }} {{ src.width }}w" type="{{ src.mime }}" />
      {{ end }}
    {{ end }}
    <img src="{{ v.original }}" width="{{ v.originalWidth }}" height="{{ v.originalHeight }}" alt="" />
  </picture>
{{ else }}
  <img src="{{ v.original }}" alt="" />
{{ end }}
```

Returned map:

| Key              | Type   | What |
|------------------|--------|------|
| `original`       | string | URL of the passthrough original (site-absolute) |
| `originalWidth`  | int    | Pixel width of the source (`0` if unknown) |
| `originalHeight` | int    | Pixel height of the source (`0` if unknown) |
| `variants`       | list   | One `{width, format, url, mime}` per generated variant |

`srcset` is a one-liner shorthand for the common case where a layout
wants to drop the variant list straight into an `<img srcset=...>`
attribute for a single format:

```squiggly
<img src="/img/hero.jpg"
     srcset="{{ srcset '/img/hero.jpg' 'webp' }}"
     sizes="(min-width: 800px) 50vw, 100vw"
     alt="" />
```

Returns `""` when the requested format isn't in `[images].formats`, the
source can't be resolved, or variants weren't generated (feature off, a GIF
or an SVG, etc.).

**Cache & encoder.** Every generated filename embeds a 64-bit FNV-1a
hash of the source bytes (`hero-640w.<hash>.webp`), so re-running the
build on an unchanged image makes nothing again, and editing the image
replaces every variant in one shot.

Widths above the source's own width are dropped (no upscaling); the
source's exact width is always included so the fallback `<img>` can
point at a same-size variant. The `original` slot at the source width
is a 1:1 byte copy rather than an encoder round-trip — keeps build time
sane on photo-heavy sites and preserves source bytes exactly.

## Conditionals

```squiggly
{{ if .page.summaryGiven }}
  <p class="lead">{{ inlinify .page.summary }}</p>
{{ end }}

{{ if .page.draft }}
  <span class="badge">Draft</span>
{{ else }}
  <span class="badge">Published</span>
{{ end }}
```

`if` is truthy on non-empty strings, non-zero numbers, non-empty lists/maps, and `true`. `null` / empty / `false` / `0` are falsy.

Logical operators: `and`, `or`, prefix `not`.

```squiggly
{{ if .page.prev or .page.next }}
  <nav>...</nav>
{{ end }}
```

## Loops

```squiggly
{{ for p <- .section.pages }}
  <li><a href="{{ p.url }}">{{ p.title }}</a></li>
{{ end }}

{{ for k, v <- .page }}
  {{ k }}: {{ v }}
{{ end }}
```

## Partials

```squiggly
{{ partial 'topbar' . }}              call partials/topbar.html with the current data
{{ partial 'page-toc' .page }}        with a different data context
```

## Defines & blocks

```squiggly
{{ define main }}
  <article>{{ .content }}</article>
{{ end }}

{{ block main . }}{{ .content }}{{ end }}    fallback content if main isn't defined
```

`define` is statement-level (no output). `block <name> <data>` looks up the named block, calls it with `<data>` as the context, falls back to its inner template if the block isn't defined.

## Builtin filters

Most squiggly builtins work as either a function or a pipe target:

```squiggly
{{ trim .page.summary }}
{{ .page.summary | trim }}
{{ .name | upper }}
{{ .x | replace 'foo' 'bar' }}
```

Useful ones:

| Builtin | What |
|---------|------|
| `length` | Length of a list / string |
| `head`  | First element of a list |
| `tail`  | All but the first |
| `trim`  | Trim whitespace |
| `upper` / `lower` | Case |
| `replace 'a' 'b'` | String substitution |
| `split 'sep'` | String split |
| `join 'sep'` | List join |

## Comments

```squiggly
{{ // squiggly's not too noisy in templates }}
```

## Scope inside loops

Inside a `{{ for x <- coll }}` block, `.foo` resolves against the
**current iterated element**, not the outer page context. Use `$.foo`
to reach back up to the top-level data root:

```squiggly
{{ for p <- .section.pages }}
  <li>
    <a href="{{ p.url }}">{{ p.title }}</a>
    {{ if p.url = $.page.url }}<span>(this page)</span>{{ end }}
  </li>
{{ end }}
```

A common pitfall: writing `{{ .site.title }}` inside a loop and
getting nothing. Use `{{ $.site.title }}` — `.site` doesn't exist on
the iterated element.
