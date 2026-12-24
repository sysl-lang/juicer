---
title: Configuration
summary: site.toml keys juicerblog reads, the per-page frontmatter conventions, and the directories that turn engine features on.
weight: 10
---

juicerblog reads its configuration from three places:

- A small set of **top-level site keys** (the same ones every juicer theme uses).
- A namespaced **`[juicerblog]` table** for theme-specific palette overrides.
- **Per-page frontmatter** for opt-in conventions like the static-page flag and the homepage layout selector.

Anything you don't set keeps the theme's defaults. juicerblog uses `[juicerblog]` so it doesn't collide with keys other themes might want.

## Quick example

A complete `site.toml` exercising every juicerblog-aware feature:

```toml
title    = "My blog"
tagline  = "a place for prose"
author   = "Ed Maxedon"
baseURL  = "https://example.com"

theme    = "juicerblog"
paginate = 5
sortBy   = "date"

# Year + month archive pages.
dateArchives = true

# Every post lives at /<year>/<month>/<slug>/.
[permalinks]
posts = ":year/:month/:slug/"

# Author registry — see [Blogging features → Author registry] for the
# full data shape. Each id is referenced from per-post `author:` /
# `authors:` frontmatter.
[[authors]]
id     = "ed"
name   = "Ed Maxedon"
bio    = "Writes about Scala, languages, and the craft of small tools."
avatar = "/img/avatar-ed.png"

[[authors.links]]
label = "GitHub"
url   = "https://github.com/edadma"

# Optional palette overrides. Defaults are warm-neutral (amber + indigo).
[juicerblog]
brand  = "#0f766e"  # teal-700
accent = "#7c3aed"  # violet-600
```

## Top-level keys

Standard juicer keys, with a note on how juicerblog uses each:

| Key            | Type    | Default      | What |
|----------------|---------|--------------|------|
| `title`        | string  | `"Untitled"` | Wordmark in the topbar; appears in `<title>` tags and the footer |
| `tagline`      | string  | (none)       | Italic line beside the wordmark; rendered as the hero subtitle on the homepage |
| `author`       | string  | `"Unnamed"`  | Footer copyright line; also drives the site-wide Atom feed `<author>` element |
| `baseURL`      | string  | `"http://localhost:8080"` | Used for absolute permalinks, sitemap, OpenGraph, atom feeds |
| `theme`        | string  | (required)   | Set this to `"juicerblog"` |
| `paginate`     | int     | `10`         | Posts per page in a section's list (`folder.html`). The home page always has the five latest posts, and the archive page all of them |
| `sortBy`       | string  | `"weight"`   | Order of a section's list. Set it to `"date"` for a blog: "Older" and "Newer" under a post lead to its neighbours in time only then, and otherwise to the pages before and after it in [reading order](/reference/template-data/#page-ordering). The home page, the archive and the tag and author pages are by date whatever it says |
| `description`  | string  | (none)       | Meta description of a page without a summary, and the site's description in the structured data |
| `favicon`      | string  | (none)       | Path of the favicon |
| `customCSS`    | array   | (none)       | Style sheets of your own, loaded after the theme's, in the order given |

The `[permalinks]`, `dateArchives`, and `[[authors]]` tables are engine-level features documented at [Blogging features](/concepts/blogging/). juicerblog renders the layouts that surface them; the engine's job is unchanged.

## `[juicerblog]` keys

A table for the palette, the fonts and the sizes, with a logo for the topbar. All keys are optional. Defaults are:

| Key                      | Type   | Default     | What |
|--------------------------|--------|-------------|------|
| `juicerblog.brand`       | color  | `#c2410c`   | Primary brand color — links on hover, the bar beside a quotation, reading-progress bar |
| `juicerblog.brandStrong` | color  | `#9a3412`   | Text of the series badge, and in light mode of a tag under the pointer |
| `juicerblog.brandSoft`   | color  | `#fed7aa`   | Background of the series badge, and of a tag under the pointer |
| `juicerblog.accent`      | color  | `#4338ca`   | Default link color in prose (indigo-700 — readable against cream paper) |
| `juicerblog.leaf`        | color  | `#16a34a`   | "Confirmation green" — the copy-button "Copied" flash |
| `juicerblog.fontSans`    | string | system sans-serif stack | Interface face: navigation, dates, tags |
| `juicerblog.fontSerif`   | string | `"Iowan Old Style", "Source Serif Pro", "Charter", Georgia, …` | Body text, and the site's name |
| `juicerblog.fontMono`    | string | `"SF Mono", "Menlo", "Consolas", …` | Code, and the dates in the archive |
| `juicerblog.measure`     | length | `38rem`     | Width of the prose column |
| `juicerblog.gutter`      | length | `1.5rem`    | Space at the sides of the page |
| `juicerblog.radiusLg`    | length | `0.625rem`  | Corners of code blocks and cards |
| `juicerblog.logo`        | string | (none)      | Path of a picture shown before the site's name in the topbar |

Any CSS color expression works: hex, `rgb(...)`, `hsl(...)`, `oklch(...)`, named colors. Values are dropped into a `<style>` block in `<head>` after `juicerblog.css` and your `customCSS`, redefining the named CSS variables.

In light mode `brand`, `brandStrong`, `accent` and `leaf` are [a deeper shade where they are the color of words](/reference/theming/#words-in-the-light-colours), if the color itself is too pale to read. Of the theme's own only `leaf` is.

The dark palette has keys of its own. Where you set a light color and not its `Dark` one, dark mode has a [lighter shade of yours](/reference/theming/#dark-mode-from-the-light-colours), and `brandSoft` a thin tint of its hue. The defaults are:

| Key                          | Default                    |
|------------------------------|----------------------------|
| `juicerblog.brandDark`       | `#fb923c`                  |
| `juicerblog.brandStrongDark` | `#fdba74`                  |
| `juicerblog.brandSoftDark`   | `rgba(251, 146, 60, 0.18)` |
| `juicerblog.accentDark`      | `#a5b4fc`                  |
| `juicerblog.leafDark`        | `#4ade80`                  |

The site is light for everyone unless you turn the dark palette on:

```toml
[juicerblog]
darkMode = true
```

Every page then follows the reader's system, and the topbar has a button that switches between light and dark. The reader's choice is remembered in the browser. Printed pages are always light. `darkMode` is `false` by default.

## What the topbar links to

The topbar has a link for each of these that the site has:

| Link      | Is there when |
|-----------|---------------|
| Archive   | there is a page at `/archive/`; the home page's "All posts" goes there too |
| Tags      | a post has a tag |
| Authors   | `[[authors]]` has anyone in it |
| About     | there is a page at `/about/` |

In a site with several languages, what counts is the page in the reader's language. For other links, put a `partials/topbar.html` of your own in the site.

## Per-page frontmatter

Three frontmatter keys shape a page in juicerblog:

| Field      | Type   | What |
|------------|--------|------|
| `static`   | bool   | When `true`, the page renders without post chrome — no date/reading-time line, no series badge, no prev/next nav. Use it for about / colophon / contact pages so they look like clean essays, not posts. Pages with `static: true` are also filtered out of the home post list, the per-tag archives, the per-author archives, and `.site.posts` / `.site.pagesByYear`. |
| `layout`   | string | When set, juicer renders the page through `_default/<layout>.html` instead of the default `file.html` / `folder.html`. juicerblog ships two layouts to choose this way: `home` and `archive`. |
| `series`   | string | (Engine feature.) When set, the post is part of a series — juicerblog adds a progress badge ("Reading on screens · Part 2 of 3") above the body and an "In this series" sidebar after the body. See [Blogging features → Series](/concepts/blogging/#series--multi-part-posts) for the full data shape. |

A typical post:

```markdown
---
title: A whirlwind tour of Scala 3
date: 2024-11-18
author: ed
tags: [scala, language]
summary: Five things Scala 3 gets right.
---

Scala 3 cleans up a decade of accreted complexity…
```

A static page:

```markdown
---
title: About this site
author: ed
static: true
summary: Who runs this place and why.
---

This blog exists for one reason…
```

A homepage:

```markdown
---
title: My blog
layout: home
---

A short paragraph that renders inside the hero, under the title and tagline.
```

An archive landing:

```markdown
---
title: Archive
layout: archive
static: true
summary: Every post on this site, grouped by year.
---

A short intro paragraph that renders above the year-grouped list.
```

## Directory layout

The directories juicerblog cares about under your site root:

```
my-blog/
├── site.toml
├── content/
│   ├── _index.md            # the homepage (often layout: home)
│   ├── archive.md           # the archive page (layout: archive, static: true)
│   ├── about.md             # static: true
│   └── *.md                 # posts (with date, author, tags, etc.)
├── grammars/
│   ├── scala.tmLanguage.json
│   ├── javascript.tmLanguage.json
│   └── ...
└── static/                  # site-side asset overrides (avatars, og images)
    ├── img/avatar-ed.png
    └── og-default.png
```

`grammars/` adds languages to the syntax highlighting — covered in its own section below.

## Syntax highlighting

juicerblog renders code blocks through juicer's [highlighter integration](/concepts/blogging/) — TextMate grammars at build time, no JavaScript runtime, no FOUC. The integration is engine-level (any juicer theme benefits); juicerblog ships the `.hl-*` CSS palette that turns the spans into colors.

To add a language, drop a `<lang>.tmLanguage.json` file into `<src>/grammars/`:

```
my-blog/grammars/
├── scala.tmLanguage.json
├── javascript.tmLanguage.json
├── python.tmLanguage.json
└── rust.tmLanguage.json
```

The `<lang>` part of the filename matches the fence's language tag — a fenced block opened with ` ```scala ` looks for `grammars/scala.tmLanguage.json`. juicer colours the common languages without any grammar here, and one here wins over its own. Languages with no grammar render as plain `<pre><code>` (no error).

[= tip =]
**Where to get grammars.** Almost every VS Code language extension ships a TextMate grammar file. Grab them from the language's official VS Code extension repository — for example, [scala-lang/vscode-scala-syntax](https://github.com/scala/vscode-scala-syntax) for Scala. Drop the `.tmLanguage.json` file directly into your `grammars/` directory.
[= /tip =]

[= note =]
**A site needs no `grammars/` directory for the common languages.** juicer has grammars for them, and the theme's CSS colours what they find. A `grammars/` directory is for other languages, or to replace one of juicer's own.
[= /note =]

The classes the theme styles, with their default light-mode colors:

| Class             | Color (light) | Color (dark)  | What kinds of tokens |
|-------------------|---------------|---------------|----------------------|
| `.hl-keyword`     | `#9a3412`     | `#fb923c`     | `class`, `def`, `if`, `for`, `match`, `import`, etc. |
| `.hl-string`      | `#166534`     | `#86efac`     | String literals (single, double, triple) |
| `.hl-comment`     | `#78716c`     | `#a8a29e`     | Line + block comments (italic) |
| `.hl-number`      | `#b45309`     | `#fdba74`     | Numeric literals |
| `.hl-type`        | `#1d4ed8`     | `#93c5fd`     | Type names (capitalized identifiers in most grammars) |
| `.hl-function`    | `#6d28d9`     | `#c4b5fd`     | Function / method names — when the grammar tags them |
| `.hl-variable`    | inherit       | inherit       | Variable references |
| `.hl-operator`    | `#44403c`     | `#d6d3d1`     | `=>`, `::`, etc. — when the grammar tags them |
| `.hl-punctuation` | `#78716c`     | `#a8a29e`     | Brackets, commas, semicolons, dots |

Override any of these from your site's `static/site.css` (listed under `customCSS`, and so loaded after the theme's stylesheet) if the defaults don't match your site's palette.

## Going beyond config

Drop a file with the same path under your own site to override anything in the theme — this is the ordinary [theme overlay](/concepts/themes/) pattern:

| You want to change… | Override at… |
|---------------------|--------------|
| The topbar nav      | `<src>/partials/topbar.html` |
| The footer markup   | `<src>/partials/footer.html` |
| The byline          | `<src>/partials/post-byline.html` |
| The series sidebar  | `<src>/partials/series-nav.html` |
| The 404 page        | `<src>/layouts/_default/404.html` |
| Custom CSS          | `<src>/static/site.css` (and list it under `customCSS` in `site.toml`) |

Site files **always** win over theme files, so overrides are a one-file-at-a-time operation — no forking the theme.

## SEO

Every juicer theme ships a shared SEO partial (`partials/seo.html`) that emits the standard meta block: description (with site-level fallback), canonical link, author meta, robots `noindex`, OpenGraph + Twitter cards (via the `ogTags` builtin), Atom feed discovery, and theme-specific JSON-LD structured data. The engine separately writes `sitemap.xml` and `robots.txt`. This section documents the knobs.

### Site-wide keys

```toml
description = "A monthly journal of small tools and small wins."   # used as default meta description and JSON-LD site description
ogImage     = "/og/default.png"                                    # fallback OpenGraph image (absolute URL or site-relative path)

# robots.txt
robots   = true                                                    # default; set false to suppress robots.txt entirely (ship your own in static/)
noindex  = false                                                   # default; set true for staging/preview domains — emits Disallow: / for the whole site
disallow = ["/drafts/", "/staging/"]                               # additional Disallow lines (string or array of strings)
```

### Per-page frontmatter

```yaml
---
title: A short post about something
summary: A one-sentence dek for search results and OG cards.
image: /img/post-hero.jpg          # used by ogTags + JSON-LD BlogPosting
ogImage: /img/post-social.jpg      # explicit OG image, wins over `image`
ogTitle: A snappier social headline # explicit OG title, wins over `title`
ogDescription: Tightened for socials # explicit OG description, wins over `summary`
noindex: true                       # excluded from sitemap.xml, JSON-LD suppressed, <meta robots> emitted
---
```

### Structured data emitted

juicerblog emits these JSON-LD `@type`s:

| Page | Schema |
|------|--------|
| Root section (`content/_index.md`) | `WebSite` |
| Non-section page with `date:` | `BlogPosting` (with author / image / dateISO) |
| Any page with ancestors | `BreadcrumbList` (built from `.page.ancestors`) |

`noindex: true` suppresses ALL JSON-LD on that page — a deliberately-hidden page should not advertise itself to crawlers in any form.

### Overriding the SEO partial

To customize, drop a file at `<src>/partials/seo.html` (or `seo-jsonld.html` for just the structured-data part). The site override wins over the theme's copy with no forking.
