---
title: Configuration
summary: Every site-config key the juicerdocs theme reads, with defaults.
weight: 10
---

juicerdocs reads its configuration from two places in `site.toml`:

- A small set of **top-level site keys** (such as the site's title, which juicer itself uses too, and the `showCopyright` flag).
- A namespaced **`[juicerdocs]` table** for theme-specific knobs — logo, brand colors, dark-mode overrides, fonts and sizes.

Anything you don't set keeps the theme's defaults. Themes can read from any TOML namespace; juicerdocs uses `[juicerdocs]` so it doesn't collide with the keys other themes might want.

## Quick example

```toml
title           = "My Project"
author          = "Acme Inc."
baseURL         = "https://docs.acme.example/"

theme           = "juicerdocs"
headingShift    = 0
showCopyright   = true

[juicerdocs]
logo            = "/acme-logo.png"
brand           = "#3b82f6"        # blue-500
brandStrong     = "#2563eb"        # blue-600
brandSoft       = "#dbeafe"        # blue-100
accent          = "#0891b2"        # cyan-600
leaf            = "#10b981"        # emerald-500

# Dark-mode colors (without one, dark mode has a lighter shade of the light color)
brandDark       = "#60a5fa"
brandStrongDark = "#93c5fd"
brandSoftDark   = "rgb(59 130 246 / .12)"
accentDark      = "#22d3ee"
leafDark        = "#34d399"
```

## Top-level keys (read by juicerdocs)

| Key             | Type    | Default      | What it does |
|-----------------|---------|--------------|--------------|
| `title`         | string  | `"Untitled"` | Wordmark in the topbar; appears in `<title>` tags |
| `author`        | string  | `"Unnamed"`  | Footer copyright (only when `showCopyright = true`) |
| `baseURL`       | string  | `"http://localhost:8080"` | Used for absolute permalinks, sitemap, OpenGraph |
| `theme`         | string  | (required)   | Set this to `"juicerdocs"` to activate the theme |
| `headingShift`  | int     | `2`          | The juicerdocs layout already provides an outer `<h1>{{ .page.title }}</h1>`, so set this to `0` for `## Foo` markdown to render as `<h2>` (the natural docs-author convention) |
| `showCopyright` | bool    | `false`      | When true, the footer renders a `© {{ .site.author }}` line beside the "Built with Juicer" attribution |
| `hideJuicerCredit` | bool | `false`      | When true, the footer leaves out that attribution |
| `description`   | string  | (none)       | Meta description of a page without a summary, and the site's description in the structured data |
| `favicon`       | string  | (none)       | Path of the favicon. Without it the logo is the favicon |
| `repoURL`       | string  | (none)       | Address of the repository: a GitHub button in the topbar and a "Star on GitHub" button on the home page |
| `customCSS`     | array   | (none)       | Style sheets of your own, loaded after the theme's, in the order given |

## `[juicerdocs]` keys

### Logo

| Key                | Type   | Default            | What |
|--------------------|--------|--------------------|------|
| `juicerdocs.logo`  | string | (none)             | Path (relative to your site root) of the logo image. Drop your file into `<src>/static/` and point this at it. Used in the topbar, the hero on the home page, the 404 page, and as the favicon unless the site sets `favicon`. |
| `juicerdocs.icon`  | string | (none)             | Path of a picture for the topbar alone, in place of the logo — for a logo that has the project's name in it, which the topbar writes beside the picture already. |

Without a logo those places have no picture. The theme brings juicer's own logo at `/juicer-logo.png`, which will do to try the setting.

### Hero call-to-action

| Key                       | Type | Default | What |
|---------------------------|------|---------|------|
| `juicerdocs.getStarted`   | bool | `true`  | The homepage hero shows a primary "Get started" button linking to `/getting-started/`. Set it to `false` for a site that doesn't have a getting-started section. |
| `juicerdocs.version`      | string | (none) | A line of small text above the hero's title, such as `"v1.2.0"`. |

The hero also shows a secondary "Star on GitHub" button when the top-level `repoURL` is set (see [Theming reference → Site-wide chrome keys](/reference/theming/#site-wide-chrome-keys)). When **both** are off — `getStarted = false` and no `repoURL` — the action row collapses entirely and the hero ends at its summary paragraph (no reserved empty space).

The title and the paragraph of the hero are the home page's own, from the frontmatter of `content/_index.md`:

```yaml
---
title: My Project
heroTitle: Documentation for
heroHighlight: my project
heroSuffix: "!"
summary: One sentence under the title. It can have **Markdown** in it.
---
```

| Field           | Default | What |
|-----------------|---------|------|
| `heroTitle`     | (none)  | The hero's title. Without it the hero shows the page's `title`, and the two fields below do nothing |
| `heroHighlight` | (none)  | The words after it, in the gradient from `brand` to `accent` |
| `heroSuffix`    | `"."`   | What follows the highlighted words |
| `splash`        | `true` on the home page, `false` elsewhere | A wider page, with no sidebar, no page TOC, no breadcrumbs and no previous / next links. Any page can set it, and the home page can turn it off |

### Sidebar

| Key                       | Type | Default | What |
|---------------------------|------|---------|------|
| `juicerdocs.sidebarOpen`  | bool | `false` | When true, every sidebar section starts open. By default only the sections leading to the current page do. |

The sidebar follows the content tree, or the [`nav`](/reference/config/#navigation--nav) array when `site.toml` sets one. A `nav` label opens a group that holds the pages after it. A page that a `[permalinks]` rule moved to another URL is listed with that URL.

A reader can open or fold any section with the button beside its name, and the choice lasts for the browser tab. Without JavaScript every section is open.

### Edit link

| Key                  | Type   | Default | What |
|----------------------|--------|---------|------|
| `juicerdocs.editURL` | string | (unset) | The web address of your content directory in the repository's editor. When set, every page except the home page ends with an "Edit this page" link. |

```toml
[juicerdocs]
editURL = "https://github.com/acme/project/edit/main/docs/content/"
```

The file's path below `contentDir` is added to it. The file's name is worked out from the last part of the page's URL, so give a page its own full address with `editURL` in frontmatter where the two differ: a `[permalinks]` rule that uses `:title`, a number that `stripPrefix` takes off the name, a space in it, a page that is the `index.md` of its own directory, or a file that does not end in `.md`. `editURL: false` leaves the link out, for a generated page say.

### Brand colors (light mode)

| Key                          | Type   | Default     | What |
|------------------------------|--------|-------------|------|
| `juicerdocs.brand`           | color  | `#d61472`   | Primary brand color — links, button fills, sidebar active borders, hero gradient start |
| `juicerdocs.brandStrong`     | color  | `#a30d57`   | Hover state for primary buttons, and selected text |
| `juicerdocs.brandSoft`       | color  | `#fce7f3`   | Soft brand tint — the sidebar's current page and hover, inline code, badges, card icons, the hero's background |
| `juicerdocs.accent`          | color  | `#6f1f9e`   | Secondary accent — hero gradient end, and a tint in the hero's background |
| `juicerdocs.leaf`            | color  | `#65a30d`   | "Confirmation green" — copy-button "copied" state |

Any CSS color expression works: hex (`#...`), `rgb(...)`, `hsl(...)`, `oklch(...)`, `color-mix(...)`, named colors. The values are dropped into `<style>` declarations, so anything CSS would accept here works.

### Brand colors (dark mode overrides)

| Key                              | Type   | Default                       |
|----------------------------------|--------|-------------------------------|
| `juicerdocs.brandDark`           | color  | `#ec4899`                     |
| `juicerdocs.brandStrongDark`     | color  | `#f472b6`                     |
| `juicerdocs.brandSoftDark`       | color  | `rgba(236, 72, 153, 0.18)`    |
| `juicerdocs.accentDark`          | color  | `#c084fc`                     |
| `juicerdocs.leafDark`            | color  | `#a3e635`                     |

These apply when the user toggles dark mode (or the page loads with the `prefers-color-scheme: dark` system preference). A color you set in neither table keeps the default above. Where you set a light color and not its `Dark` one, dark mode has a [lighter shade of yours](/reference/theming/#dark-mode-from-the-light-colours), and `brandSoft` a thin tint of its hue. A printed page is black on white, whatever you set.

[= tip =]
**Picking a palette.** A handy starting point: pick a brand hue, then derive `brandStrong` (≈10% darker), `brandSoft` (very light tint at ~95% lightness), `brandDark` (≈10% lighter — dark mode wants more luminance), `brandStrongDark` (slightly lighter still), `brandSoftDark` (transparent overlay at ~12% alpha). Tools like [oklch.com](https://oklch.com/) and [coolors.co](https://coolors.co/) make this fast.
[= /tip =]

### Fonts and sizes

| Key                     | Type   | Default                 | What |
|-------------------------|--------|-------------------------|------|
| `juicerdocs.fontSans`   | string | `'Inter', -apple-system, …` | All text but code |
| `juicerdocs.fontMono`   | string | `'JetBrains Mono', ui-monospace, …` | Code, file trees, keys, and the hero's version |
| `juicerdocs.contentMax` | length | `48rem`                 | Greatest width of the content column. A splash page has a width of its own |
| `juicerdocs.sidebarW`   | length | `16rem`                 | Width of the sidebar |
| `juicerdocs.railW`      | length | `18rem`                 | Width of the "On this page" rail |
| `juicerdocs.radiusLg`   | length | `0.5rem`                | Corners of cards, buttons, folded blocks, pictures and the search window |

The values are CSS too. The theme loads Inter and JetBrains Mono from Google Fonts; a style sheet under `customCSS` can load another face.

### Math

| Key               | Type | Default | What |
|-------------------|------|---------|------|
| `juicerdocs.math` | bool | `false` | Loads [KaTeX](https://katex.org/) from a CDN on every page, which sets the formulas between `$…$` and `$$…$$`. Without it a page shows their TeX source. |

## Card icons

The home page shows a card for each top-level section. Name an icon in the section's `_index.md`:

```yaml
---
title: Getting started
icon: rocket
---
```

The names are `rocket`, `book`, `code`, `terminal`, `server`, `settings`, `shield`, `lock`, `key`, `package`, `puzzle`, `lightbulb`, `compass`, `help`, `chart`, `bolt`, `swap`, `list`, `globe`, `cloud`, `database`, `palette`, `layers`, `users` and `document`. Any other name, or none, gives a neutral grid. To add your own, override `partials/card-icon.html`.

## Terminal sessions

Use the language `console` for a block that shows commands with their output. Its copy button takes only the lines starting with `$ `, without the prompt:

```console
$ juicer build \
    -s docs
$ ls _site
index.html
```

A command goes on after a trailing backslash, and on lines starting with the shell's `> ` prompt. A block with no `$ ` line is copied whole.

## Printing

A printed page is its article and the footer, in black on white: no navigation or buttons, folded parts and tabs all shown, and the address after each external link. Code keeps 80 columns on A4 and Letter paper.

## Where the values land

The `<head>` partial emits a `<style>` block after `juicerdocs.css` and your `customCSS`, redefining only the variables you've set:

```css
:root:not([data-theme="dark"]) {
  --brand:        #3b82f6;   /* from juicerdocs.brand */
  --brand-strong: #2563eb;   /* from juicerdocs.brandStrong */
  /* ... */
}
:root[data-theme="dark"] {
  --brand:        #60a5fa;   /* from juicerdocs.brandDark */
  /* ... */
}
```

Anything not set falls through to the defaults declared at the top of `juicerdocs.css`. The theme always toggles between light and dark via the `data-theme` attribute on `<html>`, set by the pre-paint script in `<head>`.

## Going beyond config

Drop a file with the same path under your own site to override anything in the theme — this is the ordinary [theme overlay](/concepts/themes/) pattern:

| You want to change… | Override at… |
|---------------------|--------------|
| The topbar          | `<src>/partials/topbar.html` |
| The footer markup   | `<src>/partials/footer.html` |
| The "Note" callout  | `<src>/shortcodes/note.html` |
| The 404 page        | `<src>/layouts/_default/404.html` |
| Custom CSS          | `<src>/static/site.css` (and list it under `customCSS` in `site.toml`) |

Site files **always** win over theme files, so overrides are a one-file-at-a-time operation — no forking the theme.

## SEO

Every juicer theme ships a shared SEO partial (`partials/seo.html`) that emits the standard meta block: description (with site-level fallback), canonical link, author meta, robots `noindex`, OpenGraph + Twitter cards (via the `ogTags` builtin), Atom feed discovery, and theme-specific JSON-LD. The engine separately writes `sitemap.xml` and `robots.txt`.

### Site-wide keys

```toml
description = "Reference and how-to docs for the juicer static site generator."
ogImage     = "/og/default.png"

robots   = true
noindex  = false                  # set true for staging/preview domains
disallow = ["/internal/"]
```

### Per-page frontmatter

```yaml
---
title: Configuration reference
summary: A one-sentence dek for search results and OG cards.
image: /img/og/configuration.png
ogTitle: A snappier social headline
ogDescription: Tightened for socials
noindex: true   # excluded from sitemap, JSON-LD suppressed, <meta robots> emitted
---
```

### Structured data emitted

juicerdocs emits `TechArticle`, which is more specific than `Article`, on every page but the home page:

| Page | Schema |
|------|--------|
| Root section | `WebSite` |
| Every other page | `TechArticle` |
| Any page with ancestors | `BreadcrumbList` (search engines can show it as the page's place in the site) |

`noindex: true` suppresses ALL JSON-LD on that page.

### Overriding the SEO partial

Drop a file at `<src>/partials/seo.html` (or `seo-jsonld.html` for just the structured-data part). Site overrides win over the theme's copy.
