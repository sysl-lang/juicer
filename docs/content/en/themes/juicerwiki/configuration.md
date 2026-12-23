---
title: Configuration
summary: site.toml keys juicerwiki reads, per-note frontmatter, and the [juicerwiki] palette table.
weight: 10
---

juicerwiki reads its configuration from three places:

- A small set of **top-level site keys** (the same ones every juicer theme uses, plus `topnav` and `links`).
- A namespaced **`[juicerwiki]` table** for palette + typography overrides.
- **Per-note frontmatter** — flat content tree, one note per file.

## Quick example

```toml
title    = "Field Notes"
tagline  = "A reading wiki on computing"
author   = "ed"
baseURL  = "https://fieldnotes.example"
theme    = "juicerwiki"

[[topnav]]
label = "Tags"
url   = "/tags/"

[[topnav]]
label = "About"
url   = "/about/"
```

A minimal note (`content/zettelkasten.md`):

```markdown
---
title: Zettelkasten
date: 2024-02-10
tags: [method, history]
summary: A note-taking method built around small atomic notes that link to each other.
---

Body in markdown. Link other notes liberally — this note shows up in the
backlinks panel of [Atomic Notes](/atomic-notes/) automatically.
```

And a root index that opts into the home layout (`content/_index.md`):

```markdown
---
title: Field Notes
layout: home
---

Optional intro paragraph shown above the tag cloud.
```

## Top-level keys

| Key                | Type        | Default | Notes |
|--------------------|-------------|---------|-------|
| `title`            | `String`    | `"Untitled"` | Brand text in topbar + footer; `<title>` element. |
| `tagline`          | `String`    | unset   | Italic subtitle next to the brand in the topbar, and under the title on the home page. It is also added to `<title>` on a page with the site's own title. |
| `description`      | `String`    | unset   | `<meta name="description">` of a page without a summary, and the site's description in the structured data. |
| `author`           | `String`    | `"Unnamed"` | Footer copyright line. |
| `baseURL`          | `String`    | `"http://localhost:8080"` | Standard juicer key. |
| `theme`            | `String`    | required | Set to `"juicerwiki"`. |
| `favicon`          | `String`    | unset   | Path to a favicon. |
| `hideJuicerCredit` | `Boolean`   | `false` | Set `true` to remove the "Built with juicer" line. |
| `topnav`           | `[[topnav]]` | unset  | Array of `{label, url}` entries shown in the topbar. |
| `links`            | `[[links]]` | unset   | Array of `{label, url}` entries shown in the footer. |
| `customCSS`        | `[String]`  | unset   | Style sheets of your own, loaded after the theme's, in the order given. |

## Per-note frontmatter

| Key       | Type     | What |
|-----------|----------|------|
| `title`   | `String` | Required — the note's display name. |
| `date`    | `String` | Puts the note in the home page's list, the newest first; a note without a date is not in it. Also drives the Article JSON-LD `datePublished`. |
| `tags`    | `List`   | Single string or list. Each tag generates a `/tags/<slug>/` archive page. |
| `summary` | `String` | Shown under the note's title, on the home list, in `<meta name="description">`, and in *other* notes' backlinks panels. Without it there is nothing under the title, and the others have the beginning of the note. |

## `[juicerwiki]` palette + typography overrides

```toml
[juicerwiki]
brand        = "#3b2c1e"   # walnut ink
brandStrong  = "#1f150c"
accent       = "#7a4a1c"   # umber accent
fontSans     = "'Inter', system-ui, sans-serif"
fontSerif    = "'Crimson Pro', Georgia, serif"

# Dark-mode overrides
brandDark    = "#f1e7d6"
accentDark   = "#d99a52"
```

| Key               | Default (light) | Default (dark) | What |
|-------------------|-----------------|----------------|------|
| `brand`, `brandDark` | `#2b2014`    | `#ecdfca`      | The site's name, headings, and the titles in lists of notes. The default is the color of the text |
| `brandStrong`, `brandStrongDark` | `#1f150c` | `#ffffff` | A link in the text under the pointer |
| `brandSoft`, `brandSoftDark` | `#f3ecdc` | `#251d14` | Background of a search result and of the theme button under the pointer |
| `accent`, `accentDark` | `#7a4a1c`  | `#d99a52`      | Links, the bar beside a quotation, and what is under the pointer in the menus and lists |
| `fontSans`        | system sans-serif stack | | Menus, dates, tags, search |
| `fontSerif`       | `'Crimson Pro', 'Iowan Old Style', …` | | The text, headings, and the site's name |
| `fontMono`        | `ui-monospace, 'SF Mono', …` | | Code, and the counts of tags |

Where you set a light color and not its `Dark` one, dark mode has a [lighter shade of yours](/reference/theming/#dark-mode-from-the-light-colours), and `brandSoft` a thin tint of its hue. The theme loads no fonts: a face that readers may not have needs a style sheet under `customCSS` that loads it.

See [Reference → Theming](/reference/theming/) for the shared theming model.

## Client-side search

juicer auto-generates `/search.json` for every site: a list with the `title`, `url`, `summary` and plain-text `content` of each page, and its `lang` on a site with several languages. juicerwiki ships a `search` partial that fetches it lazily on first modal open and runs an in-memory substring match. No backend, no API, no third-party service.
