---
title: Configuration
summary: Every site-config key juicerstudy reads, every palette / typography / sizing token, and the per-page frontmatter conventions.
weight: 10
---

juicerstudy reads its configuration from three places in `site.toml`
plus per-page frontmatter:

- A small set of **top-level site keys** (the same ones every juicer
  theme uses — `title`, `author`, `baseURL`, etc.).
- A namespaced **`[juicerstudy]` table** for theme-specific
  knobs — palette, typography, sizing, the `math` opt-in.
- **Per-page frontmatter** for opt-ins like the right-rail TOC and
  the page's own summary lead.

Anything you don't set keeps the theme's defaults. juicerstudy uses
`[juicerstudy]` so it doesn't collide with the keys other themes
might want.

## Quick example

A complete `site.toml` exercising every juicerstudy-aware feature:

```toml
title    = "Marginalia"
author   = "a slow reader"
baseURL  = "https://example.com"

theme    = "juicerstudy"
headingShift = 0

[juicerstudy]
# Optional KaTeX rendering. Off by default — sites without math
# don't pay the script + stylesheet cost.
math = true

# Logo for the topbar wordmark + the <link rel=icon> fallback.
# Top-level `favicon` wins over this for the icon tag.
logo = "/site-logo.png"

# Palette — a quiet scholarly grey with amber accent.
brand           = "#475569"   # slate-600 — primary
brandStrong     = "#334155"   # slate-700 — hover
brandSoft       = "#f1f5f9"   # slate-100 — backgrounds
accent          = "#b45309"   # amber-700 — secondary, link-like
leaf            = "#65a30d"   # lime-600  — success / leaf

brandDark       = "#94a3b8"
brandStrongDark = "#cbd5e1"
brandSoftDark   = "rgb(148 163 184 / .12)"
accentDark      = "#fbbf24"
leafDark        = "#a3e635"
```

## Top-level keys (read by juicerstudy)

| Key             | Type    | Default      | What it does |
|-----------------|---------|--------------|--------------|
| `title`         | string  | `"Untitled"` | Wordmark in the topbar; appears in `<title>` tags |
| `author`        | string  | `"Unnamed"`  | Footer copyright line (only when `showCopyright = true`), and the author of the Atom feed |
| `baseURL`       | string  | `"http://localhost:8080"` | Used for absolute permalinks, sitemap, atom feed |
| `theme`         | string  | (required)   | Set this to `"juicerstudy"` |
| `headingShift`  | int     | `2`          | The juicerstudy layout already provides an outer `<h1>{{ .page.title }}</h1>`, so set this to `0` if your markdown bodies start at `##` (the natural prose convention) |
| `favicon`       | string  | (none)       | Path (relative to your site root) of the `<link rel=icon>`. When unset, `[juicerstudy].logo` is used as fallback. |
| `customCSS`     | array   | `[]`         | Site-supplied stylesheets, loaded after `juicerstudy.css` so they can override anything. See [Theming](/reference/theming/). |
| `repoURL`       | string  | (none)       | Address of the "View on GitHub" button in the hero, which `juicerstudy.repoCTA` turns on |
| `showCopyright` | bool    | `false`      | When true, the footer renders a `© {{ .site.author }}` line beside the "Built with Juicer" attribution |
| `hideJuicerCredit` | bool | `false`      | When true, suppresses the "Built with Juicer · Theme: juicerstudy" line in the footer |

## `[juicerstudy]` keys

### Optional features

| Key                       | Type   | Default | What |
|---------------------------|--------|---------|------|
| `juicerstudy.math`        | bool   | `false` | When true, loads KaTeX (CSS + JS + auto-render) from CDN, at a fixed version, and renders `$…$` and `$$…$$` math in the body. Sites that don't need math leave it off, and their pages don't load it. |
| `juicerstudy.logo`        | string | (none)  | Path of the logo image used in the topbar wordmark, in the hero's meta row above the title, on the 404 page, and (when no top-level `favicon` is set) as the `<link rel=icon>` fallback |

### Palette — light mode

| Key                          | Type   | Default               | What |
|------------------------------|--------|-----------------------|------|
| `juicerstudy.brand`          | color  | `#1e3a8a` (ink blue)  | Primary brand color — body link color, primary buttons, sidebar active border, inline code |
| `juicerstudy.brandStrong`    | color  | `#1e40af`             | Primary buttons under the pointer, and selected text |
| `juicerstudy.brandSoft`      | color  | `rgba(30,58,138,.10)` | Soft brand tint — inline code, badges, table rows and search results under the pointer, selection highlight |
| `juicerstudy.accent`         | color  | `#92400e`             | Secondary accent — the far end of the gradient on the hero's highlighted word, and the glow behind the hero |
| `juicerstudy.leaf`           | color  | `#166534`             | "Confirmation green" — copy-button "copied" state |

Any CSS color expression works: hex (`#...`), `rgb(...)`, `hsl(...)`, `oklch(...)`, `color-mix(...)`, named colors. The values land in a `<style>` block emitted after `juicerstudy.css`.

### Palette — dark mode overrides

| Key                              | Type   | Default                       |
|----------------------------------|--------|-------------------------------|
| `juicerstudy.brandDark`          | color  | `#93c5fd`                     |
| `juicerstudy.brandStrongDark`    | color  | `#bfdbfe`                     |
| `juicerstudy.brandSoftDark`      | color  | `rgba(147, 197, 253, 0.14)`   |
| `juicerstudy.accentDark`         | color  | `#fdba74`                     |
| `juicerstudy.leafDark`           | color  | `#86efac`                     |

Where you set a light color and not its `Dark` one, dark mode has a [lighter shade of yours](/reference/theming/#dark-mode-from-the-light-colours), and `brandSoft` a thin tint of its hue.

### Typography

| Key                          | Type   | Default                                          | What |
|------------------------------|--------|--------------------------------------------------|------|
| `juicerstudy.fontSans`       | string | `'Inter', system-sans-stack`                     | Sans-serif face. The topbar, the footer, and labels and counts are sans by default. |
| `juicerstudy.fontSerif`      | string | `'Source Serif Pro', 'Iowan Old Style', Charter` | Serif face. The reading column inside `.juicerstudy-content`, its headings, and the names in the sidebar are serif by default. |
| `juicerstudy.fontMono`       | string | `'JetBrains Mono', ui-monospace, Menlo`          | Monospace face for code blocks + the `kbd` shortcode. |

To swap in a different font, set its `@font-face` declarations in your own `static/site.css`, add the file path to `customCSS`, and set the matching token here.

### Sizing

| Key                          | Type   | Default | What |
|------------------------------|--------|---------|------|
| `juicerstudy.contentMax`     | length | `38rem` | Max width of the reading column. Tuned for ~65ch of serif body. |
| `juicerstudy.sidebarW`       | length | `16rem` | Width of the left sidebar nav. |
| `juicerstudy.railW`          | length | `18rem` | Width of the right "On this page" rail (only emitted when a page sets `toc: true`, and shown on screens at least 1280px wide). |
| `juicerstudy.radiusLg`       | length | `0.5rem` | Border-radius for "large" surfaces — the search modal, prev/next cards, buttons, figures. |

## Per-page frontmatter

Keys juicerstudy reads from each page's frontmatter:

| Key       | Type   | Default | What |
|-----------|--------|---------|------|
| `title`   | string | (none)  | Rendered as the page's `<h1>` and the `<title>` element, and as its name in the sidebar and in lists. Give every page one: without it they are empty |
| `summary` | string | (none)  | Rendered as the `juicerstudy-lead` line under the title, and used in lists and as `<meta name=description>`. Without one there is no lead, and the others have the first paragraph of the page. Set `summary: ""` to have none there either |
| `toc`     | bool   | `false` | When true, the right-side "On this page" rail is emitted for the page (heading IDs are auto-generated from the markdown body). Off by default — most prose doesn't want it, but reference-style notes do. |
| `author`  | string | (none)  | The `id` of one of the `[[authors]]` in `site.toml`, whose name goes into `<meta name=author>` and the structured data. The page doesn't show it |
| `minutes` | int    | (none)  | Read-time hint, shown beside the page's name in the sidebar and by the `section-list` shortcode |
| `splash`  | bool   | `false` | When true, the page has no sidebar, breadcrumbs, "On this page" rail, or prev/next bar. Meant for an editorial landing |

### Root landing (`_index.md`) extras

Keys juicerstudy reads on the **root** `_index.md` to drive the
landing-page hero:

| Key                | Type   | Default | What |
|--------------------|--------|---------|------|
| `heroTitle`        | string | (none)  | Big hero headline. When set, the title text replaces the page's title in the `<h1>` and you can highlight a word after it via `heroHighlight`. |
| `heroHighlight`    | string | (none)  | A word put after `heroTitle`, rendered with the brand-gradient `juicerstudy-grad` treatment. |
| `heroSuffix`       | string | `.`     | Appended after the highlight word — typically a period or exclamation point. |
| `heroImage`        | path   | (none)  | Optional hero image, rendered through `imageVariants` for responsive `<picture>` markup. |
| `heroImageAlt`     | string | (none)  | Alt text for the hero image. |
| `heroImageCaption` | string | (none)  | Caption shown under the hero image. |

These are *root-only* — nested section landings render with a simpler
header + subsection-card grid (and ignore the hero keys).

### Site-level landing tokens

The root landing also reads these `[juicerstudy]` keys for the hero's
CTAs and its meta row:

| Key                          | Type     | Default | What |
|------------------------------|----------|---------|------|
| `juicerstudy.startReading`   | bool or string | `false` | When `true`, emits a "Start reading" CTA pointing at `/start/`. Set to a path string (e.g. `"/intro/"`) to point elsewhere. |
| `juicerstudy.repoCTA`        | bool     | `false` | When `true` *and* a top-level `repoURL` is set, emits a "View on GitHub" CTA. `repoURL` alone shows nothing: juicerstudy's topbar has no GitHub link. |
| `juicerstudy.logo`           | path     | (none)  | Logo image shown in the hero's meta row above the title. |
| `juicerstudy.version`        | string   | (none)  | Optional version chip shown next to the logo. |

## Image variants

`[images] enabled = true` in `site.toml` turns on responsive image
delivery for both the `heroImage` and any use of the `figure`
shortcode. Each image is made once,
kept by content hash, and reused across builds. See [Reference →
Image variants](/reference/config/#images--image-variant-generation) for the full configuration
surface.

```toml
[images]
enabled = true
widths  = [480, 960, 1600]
formats = ["webp", "original"]
quality = 78
```

All other juicer engine frontmatter (`date`, `weight`, `aliases`, `permalinks`, etc.) works as documented in [Reference → Frontmatter](/reference/frontmatter/) — juicerstudy doesn't override or hide any of it.

## Shortcodes

juicerstudy ships the standard juicer shortcode set plus one
study-specific one:

- **Callouts** — `note`, `tip`, `warning`, `danger`
- **Layout helpers** — `figure`, `collapse`, `tabs` / `tab`, `steps`,
  `buttons` / `button`
- **Inline** — `kbd`, `badge`, `github`
- **Embeds** — `youtube`
- **Reference** — `filetree`
- **juicerstudy-specific** — `section-list` (renders a section's
  direct children as a titled list with summaries; useful on
  authored section landings that want an explicit catalog beside
  the editorial prose). See the [shortcodes reference](/reference/shortcodes/) for the
  generic shortcode usage and call-site conventions.

[= note =]
Write `section-list` with the deferred delimiter, `\[~ section-list /~]`.
Written as `\[= section-list /=]` it renders nothing, since a shortcode
of that kind doesn't see the pages of the section. The section landing
lists its children below the prose in any case.
[= /note =]

## Where the values land

The `<head>` partial emits a `<style>` block immediately after
`juicerstudy.css`, redefining only the variables you've set:

```css
:root:not([data-theme="dark"]) {
  --brand:        #475569;   /* from juicerstudy.brand */
  --brand-strong: #334155;   /* from juicerstudy.brandStrong */
  /* ... */
}
@media screen {
  :root[data-theme="dark"] {
    --brand:      #94a3b8;   /* from juicerstudy.brandDark */
    /* ... */
  }
}
```

Anything not set falls through to the defaults declared at the top
of `juicerstudy.css`. The theme always toggles between light and
dark via the `data-theme` attribute on `<html>`, set by the
pre-paint script in `<head>` from the reader's choice, or else from
the system's.

## Going beyond config

Drop a file with the same path under your own site to override
anything in the theme — the ordinary
[theme overlay](/concepts/themes/) pattern:

| You want to change… | Override at… |
|---------------------|--------------|
| The topbar          | `<src>/partials/topbar.html` |
| The footer markup   | `<src>/partials/footer.html` |
| The 404 page        | `<src>/layouts/_default/404.html` |
| The section landing | `<src>/layouts/_default/folder.html` |
| Custom CSS          | `<src>/static/site.css` (and add `"site.css"` to `customCSS` in `site.toml`) |

Site files always win over theme files, so overrides are a
one-file-at-a-time operation — no forking the theme.

## SEO

Every juicer theme ships a shared SEO partial (`partials/seo.html`) that emits the standard meta block: description (with site-level fallback), canonical link, author meta, robots `noindex`, OpenGraph + Twitter cards (via the `ogTags` builtin), Atom feed discovery, and theme-specific JSON-LD. The engine separately writes `sitemap.xml` and `robots.txt`.

### Site-wide keys

```toml
description = "Notes and short courses on linear algebra, written for the curious."
ogImage     = "/og/default.png"

robots   = true
noindex  = false                  # set true for staging/preview domains
disallow = ["/scratch/"]
```

### Per-page frontmatter

```yaml
---
title: Eigenvalues, intuitively
summary: A one-sentence dek for search results and OG cards.
date: 2026-04-12                  # surfaces in Article JSON-LD
author: ed
image: /img/eigenvalues-card.png
ogTitle: A snappier social headline
ogDescription: Tightened for socials
noindex: true   # excluded from sitemap, JSON-LD suppressed, <meta robots> emitted
---
```

### Structured data emitted

| Page | Schema |
|------|--------|
| Root section | `WebSite` |
| Every other page | `Article` (with author / image / dateISO when present) |
| Any page with ancestors | `BreadcrumbList` |

`noindex: true` suppresses ALL JSON-LD on that page.

### Overriding the SEO partial

Drop a file at `<src>/partials/seo.html` (or `seo-jsonld.html` for just the structured-data part). Site overrides win over the theme's copy.
