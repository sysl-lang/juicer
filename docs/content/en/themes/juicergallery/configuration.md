---
title: Configuration
summary: site.toml keys juicergallery reads, per-page gallery frontmatter, and the [juicergallery] palette table.
weight: 10
---

juicergallery reads its configuration from three places:

- A small set of **top-level site keys** (the same ones every juicer theme uses, plus a few gallery-specific ones for the topbar / footer).
- A namespaced **`[juicergallery]` table** for theme-specific palette + sizing overrides.
- **Per-section frontmatter** — galleries are top-level sections whose `_index.md` carries `cover`, `summary`, and `photos:` lists.

## Quick example

```toml
title    = "Hella Studio"
tagline  = "Photography, Reykjavík"
author   = "Hella Carlsen"
baseURL  = "https://hellastudio.example"
theme    = "juicergallery"

[images]
enabled = true
widths  = [480, 960, 1600]
formats = ["webp", "original"]
quality = 78

[[topnav]]
label = "Work"
url   = "/"

[[topnav]]
label = "About"
url   = "/about/"

[contact]
email    = "studio@hellastudio.example"
location = "Reykjavík, Iceland"
```

A minimal gallery (`content/iceland-2024/_index.md`):

```markdown
---
title: Iceland 2024
date: 2024-09-15
cover: /img/iceland/cover.jpg
summary: A two-week loop around the ring road.
photos:
  - src: /img/iceland/skogafoss.jpg
    alt: Skógafoss at golden hour
    caption: Skógafoss, day one
  - /img/iceland/diamond-beach.jpg
---

Optional prose body — context, equipment notes, trip narrative.
```

And a root index that opts into the home cover-grid (`content/_index.md`):

```markdown
---
title: Hella Studio
layout: home
---

Optional intro paragraph shown above the cover grid.
```

That's enough to render the home grid, each gallery detail, and a static prose page or two.

## Top-level keys

Standard juicer keys plus a few gallery-specific ones.

| Key                | Type        | Default | Notes |
|--------------------|-------------|---------|-------|
| `title`            | `String`    | `"Untitled"` | Brand text in topbar + footer; `<title>` element. |
| `tagline`          | `String`    | unset   | Italic subtitle next to the brand in the topbar; appended to `<title>` when the page title equals the site title. |
| `description`      | `String`    | unset   | `<meta name="description">` of a page without a summary, and the site's description in the JSON-LD. |
| `author`           | `String`    | `"Unnamed"` | Footer name + copyright line, and author of the Atom feed. |
| `baseURL`          | `String`    | `"http://localhost:8080"` | Standard juicer key. |
| `theme`            | `String`    | required | Set to `"juicergallery"`. |
| `favicon`          | `String`    | unset   | Path to a favicon. |
| `hideJuicerCredit` | `Boolean`   | `false` | Set `true` to remove the "Built with juicer" line in the footer. |
| `topnav`           | `[[topnav]]` | unset  | Array of `{label, url}` entries shown in the topbar. |
| `contact`          | `Table`     | unset   | `{email, location}` — shown in the footer brand block. |
| `links`            | `[[links]]` | unset   | Array of `{label, url}` entries shown in the footer. |
| `[images]`         | `Table`     | unset   | Enables the image-variants pipeline. See the [reference](/reference/config/#images--image-variant-generation) for the full surface — required for responsive `<picture>` markup. |
| `customCSS`        | `[String]`  | unset   | Site stylesheets loaded *after* the theme CSS. |

## Per-page frontmatter (gallery sections)

| Key         | Type     | What |
|-------------|----------|------|
| `title`     | `String` | Required — the gallery's display name. |
| `date`      | `String` | Used for sort order on the home cover-grid (newest first). A gallery without one comes last and shows no date. |
| `cover`     | `String` | Path to the cover image. Required for the gallery to appear on the home grid. |
| `coverAlt`  | `String` | Alt text for the cover image. Falls back to the title. |
| `summary`   | `String` | Short description shown on the cover card and as `<meta name="description">`. Without it, it is taken from the start of the page's text. |
| `photos`    | `List`   | List of photos. Each entry is either a string (path) or a `{src, alt, caption}` map. Without `alt`, the caption is the alt text. |

On a prose page (`file.html`) the `summary` is the line under the title. Without one there is no such line.

## `[juicergallery]` palette + typography overrides

```toml
[juicergallery]
accent       = "#b45309"   # amber hover accent
fontSans     = "'Inter', system-ui, sans-serif"
fontSerif    = "'Cormorant Garamond', Georgia, serif"
gutter       = "0.6rem"    # tighter gutter → denser masonry

# Dark-mode override (applied under [data-theme="dark"])
accentDark   = "#f59e0b"
```

| Token             | Default                | What |
|-------------------|------------------------|------|
| `accent`          | `#b45309`              | Links under the pointer, links in prose, the bar beside a quotation (amber). |
| `accentDark`      | `#f59e0b`              | `accent` in dark mode. |
| `fontSans`        | system stack           | Body + UI font. |
| `fontSerif`       | `'Iowan Old Style', 'Cormorant Garamond', Georgia, …` | Headings, brand, quotations. |
| `fontMono`        | the browser's monospace font | Code. |
| `gutter`          | `1rem`                 | Space between photos, across and down, and at the sides of the page. Drop to `0.5rem` for a denser feel. |
| `radiusLg`        | `0.375rem`             | Corners of covers and photos. |
| `logo`            | unset                  | Path of a picture shown before the site's name in the topbar. |

In light mode `accent` is [a deeper shade where it is the colour of words](/reference/theming/#words-in-the-light-colours), if the colour itself is too pale to read. The theme's own is slightly.

Where you set `accent` and not `accentDark`, dark mode has a [lighter shade of yours](/reference/theming/#dark-mode-from-the-light-colours).

The theme is quiet round the photos: `accent` is its one colour, and nothing in it has the colour of `brand`, `brandStrong` or `brandSoft`. These keys set a CSS variable for a stylesheet of your own:

| Token             | Variable         | Default                | Default in dark mode |
|-------------------|------------------|------------------------|----------------------|
| `brand`, `brandDark`             | `--brand`        | `#1f2937` | `#f3f1ec` |
| `brandStrong`, `brandStrongDark` | `--brand-strong` | `#0b1220` | `#ffffff` |
| `brandSoft`, `brandSoftDark`     | `--brand-soft`   | `#e5e7eb` | `rgba(243, 241, 236, 0.16)` |

The text itself is in `--ink`, which has no key: set the variable in a stylesheet listed under `customCSS`.

See [Reference → Theming](/reference/theming/) for the shared theming model — the `[<theme>]` table contract, the `customCSS` chain, file-replacement override pattern.
