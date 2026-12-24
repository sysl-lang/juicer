---
title: Configuration
summary: site.toml keys juicerportfolio reads, per-page project frontmatter, and the [juicerportfolio] palette table.
weight: 10
---

juicerportfolio reads its configuration from three places:

- A small set of **top-level site keys** (the same ones every juicer theme uses, plus a few portfolio-specific ones for the topbar / footer / filter chips).
- A namespaced **`[juicerportfolio]` table** for theme-specific palette + sizing overrides.
- **Per-project frontmatter** — projects opt into the project layout with `layout: project`, then set hero / meta / gallery fields the layout knows about.

## Quick example

A minimal `site.toml` that produces a credible portfolio:

```toml
title    = "Studio Name"
tagline  = "Industrial design, Lisbon"
author   = "Studio Name"
baseURL  = "https://example.com"
theme    = "juicerportfolio"

[[topnav]]
label = "Work"
url   = "/"

[[topnav]]
label = "About"
url   = "/about/"

[contact]
email    = "studio@example.com"
location = "Lisbon, Portugal"

[[links]]
label = "Instagram"
url   = "https://instagram.com/example"
```

The home page is `content/_index.md`, with `layout: home`. Without an `_index.md` there is no home page. Its text is shown above the grid:

```markdown
---
layout: home
---

A sentence or two about the studio.
```

A minimal project page (`content/work/my-project.md`):

```markdown
---
title: Tobias Lounge
layout: project
year: "2024"
tagline: Bent-ash lounge chair
summary: A short subtitle about the piece.
role: Design + production drawings
client: Private commission
tools:
  - European ash
  - 12 oz canvas
  - Brass
hero: /img/work/tobias-lounge.jpg
heroAlt: Tobias lounge chair, three-quarter view
---

The body of the writeup goes here, in regular markdown.
```

That's enough to render the home grid, the project page with its
meta sidebar, and the project body. Add `category`, `gallery`, `link`
to unlock the rest.

## Top-level keys

Standard juicer keys plus a few portfolio-specific ones.

| Key                | Type        | Default | Notes |
|--------------------|-------------|---------|-------|
| `title`            | `String`    | `"Untitled"` | Brand text in topbar + footer; `<title>` element. |
| `tagline`          | `String`    | unset   | Italic subtitle next to the brand in the topbar and under the site's title on the home page; appended to `<title>` when the page has no title or has the site's. |
| `description`      | `String`    | unset   | The site's description in the structured data of the home page, and `<meta name="description">` of a page that has neither a `summary` nor any text to take one from. |
| `author`           | `String`    | `"Unnamed"` | Footer name + copyright line. |
| `baseURL`          | `String`    | `"http://localhost:8080"` | Standard juicer key. |
| `theme`            | `String`    | required | Set to `"juicerportfolio"`. |
| `favicon`          | `String`    | unset   | Path to a favicon. |
| `hideJuicerCredit` | `Boolean`   | `false` | Set `true` to remove the "Built with juicer" line in the footer. |
| `customCSS`        | `[String]`  | unset   | Site stylesheets loaded *after* the theme CSS. See [Theming → Layer 2](/reference/theming/). |
| `topnav`           | `Array`     | unset   | Topbar nav links: `[[topnav]]` rows of `{label, url}`. **Note:** keyed `topnav` because top-level `nav` is reserved by juicer for table-of-contents config. |
| `workCategories`   | `Array`     | unset   | Filter chips above the work grid: `[[workCategories]]` rows of `{label, value}`. Projects with `category = "<value>"` match the chip. |
| `contact`          | `Object`    | unset   | `{email, location}` — surfaced in the footer brand block. |
| `links`            | `Array`     | unset   | Footer external-link list: `[[links]]` rows of `{label, url}`. |

## Palette + token overrides — `[juicerportfolio]`

All optional. Anything you don't set keeps the warm-paper / rust defaults. The full mapping (which token drives which CSS variable) is documented in [Theming](/reference/theming/) — juicerportfolio follows the same pattern as the other themes.

| Key                | CSS variable     | Default                | Notes |
|--------------------|------------------|------------------------|-------|
| `brand`            | `--brand`        | `#c4633b` (warm rust)  | The single accent — link hover, active filter chip, project meta link, blockquote rule. |
| `brandStrong`      | `--brand-strong` | `#8a3f22`              | Links in the prose and in the meta sidebar, under the pointer. |
| `brandSoft`        | `--brand-soft`   | `#f4e6dc`              | The line under links in the prose and in the meta sidebar. |
| `brandDark`        | `--brand` *(dark)* | `#d6845f`            | Lifted rust for dark backgrounds. |
| `brandStrongDark`  | `--brand-strong` *(dark)* | `#f0a982`     | |
| `brandSoftDark`    | `--brand-soft` *(dark)* | `rgba(214,132,95,0.16)` | |
| `fontSans`         | `--font-sans`    | system-ui stack | Body / UI / nav face. |
| `fontSerif`        | `--font-serif`  | Iowan Old Style stack | Headings, brand, quotations, gallery captions. |
| `fontMono`         | `--font-mono`    | system mono stack | Code in writeups. |
| `measure`          | `--measure`      | `62ch` | Prose column max-width on `file.html` / `folder.html`. The writeup of a project is as wide as its column. |
| `gutter`           | `--gutter`       | `1.5rem` | Outer padding around content blocks. |
| `radiusLg`         | `--radius-lg`    | `0.375rem` | Border-radius of the pictures in the home grid and the gallery. |
| `logo`             | (none)           | unset | Path to a small image; rendered next to the brand name in the topbar. |

In light mode `brand` and `brandStrong` are [a deeper shade where they are the colour of words](/reference/theming/#words-in-the-light-colours), if the colour itself is too pale to read. The theme's own `brand` is one of these.

Where you set a light colour and not its `Dark` one, dark mode has a [lighter shade of yours](/reference/theming/#dark-mode-from-the-light-colours), and `brandSoft` a thin tint of its hue.

Nothing in the theme has the colour of `accent`, or of `leaf`. `accent` sets `--accent` (`#2b2620`; dark `#ede7d9`) for your own `customCSS`.

## Per-project frontmatter

Projects opt into the project layout by setting `layout: project`. The home grid filters by exactly that flag, so anything else (about, contact, CV) is hidden from the project listing automatically.

| Key            | Type     | What |
|----------------|----------|------|
| `layout`       | `String` | `project` to opt in. Required for the home grid + project layout. |
| `title`        | `String` | The project name. Required. |
| `weight`       | `Int`    | Place among the projects of its folder, the lowest first, in the home grid, the archive and the prev/next order. Projects without one come after, in the order of [`sortBy`](/reference/template-data/#page-ordering), which is by file name unless you set it. Where projects are in several folders, the grid has them folder by folder, and a folder's place is the `weight` of its `_index.md`. |
| `date`         | `Date`   | Used as `dateCreated` in the structured data, and shown in the archive when there is no `year`. It orders the projects only with `sortBy = "date"`. |
| `year`         | `String` | Display-only year (e.g. `"2024"` or `"2023–2024"`). Appears on the home card byline, in the meta sidebar, and in the archive. |
| `tagline`      | `String` | One-line subtitle on the home card under the title. |
| `summary`      | `String` | Italic subtitle directly under the title on the project page; also `<meta name="description">`, and its line in the archive. Without one there is no subtitle, and the others have the first paragraph of the page. Set `summary: ""` to have none there either. |
| `category`     | `String` | Matches a `value` in one of the `[[workCategories]]` rows. Drives the home-page filter chips. |
| `role`         | `String` | What you did on the project. Renders as a meta-sidebar row. Optional. |
| `client`       | `String` | Who the project was for. Omit for self-initiated work. |
| `tools`        | `[String]` | Materials / techniques / software list. Renders as small chips in the meta sidebar under "Materials". |
| `link`         | `Object` | `{label, url}` — external link in the meta sidebar (live site, shop, github, etc.). |
| `hero`         | `String` | URL of the hero image at the top of the project page. Also used as the home-card thumbnail. |
| `heroAlt`      | `String` | Alt text for the hero image. Falls back to the title. |
| `caption`      | `String` | Italic caption under the hero image. |
| `gallery`      | `[Object]` | List of `{src, alt, caption}` images rendered as a 2-up figure grid below the body. Section silently omits if absent. |

## Per-page frontmatter (non-project)

Most other pages on a portfolio site use the default `file.html`
layout (about, contact, CV, press) or `folder.html` for section
indexes (`/work/_index.md`, `/press/_index.md`).

| Key       | Type     | What |
|-----------|----------|------|
| `title`   | `String` | Page heading + `<title>`. |
| `summary` | `String` | Italic subtitle under the title of a prose page; also `<meta name="description">`, and its line in a list. Without one there is no subtitle, and the others have the first paragraph of the page. Set `summary: ""` to have none there either. |
| `date`    | `Date`   | Shown under the title in `folder.html` listings. Optional on prose pages. |
| `weight`  | `Int`    | Place in `folder.html` listings, the lowest first. Pages without one come after, in the order of `sortBy`. |

## Prev / next reading order

Project pages get `← Previous` / `Next →` nav at the bottom, sourced from the engine's `.page.prev` / `.page.next` fields. The reading order goes through the whole site, folder by folder, and each folder by `weight` and then file name. It does not stop at the projects: if `/work/` has an `_index.md`, that page is the one before the first project, and otherwise it is the last page before the folder. The page after the last project is the first of the next folder. With `sortBy = "date"` it does stop there: "Previous" is the next older project of the folder and "Next" the next newer one.

The demo's `content/work/_index.md` is intentionally minimal — it doubles as a text-list archive of all projects via `folder.html`. If you don't want a `/work/` archive page, leave the `_index.md` out.

## SEO

Every juicer theme ships a shared SEO partial (`partials/seo.html`) that emits the standard meta block: description (with site-level fallback), canonical link, author meta, robots `noindex`, OpenGraph + Twitter cards (via the `ogTags` builtin), Atom feed discovery, and theme-specific JSON-LD. The engine separately writes `sitemap.xml` and `robots.txt`.

### Site-wide keys

```toml
description = "Independent designer in Halifax, working in print + the screen."
ogImage     = "/og/portrait.jpg"

robots   = true
noindex  = false
disallow = ["/scratch/"]

# Optional: Person JSON-LD on the homepage. Drives Google's Knowledge
# Panel for an individual.
[person]
name     = "Ada Hopper"           # defaults to .site.title when omitted
jobTitle = "Graphic designer & illustrator"
image    = "/img/portrait.jpg"
email    = "hello@adahopper.com"
sameAs   = ["https://github.com/adahopper", "https://dribbble.com/adahopper"]
```

### Per-page frontmatter

```yaml
---
title: Field guide cover series
summary: A one-sentence dek for search results and OG cards.
image: /img/projects/field-guide.jpg   # used by ogTags AND CreativeWork JSON-LD
ogTitle: A snappier social headline
ogDescription: Tightened for socials
noindex: true   # excluded from sitemap, JSON-LD suppressed, <meta robots> emitted
---
```

### Structured data emitted

| Page | Schema |
|------|--------|
| Root section | `WebSite` (+ `Person` when `[person]` is set in `site.toml`) |
| Any other page with `image` | `CreativeWork` (name, url, image, description, dateCreated) |
| Any page with ancestors | `BreadcrumbList` |

`noindex: true` suppresses ALL JSON-LD on that page.

### Overriding the SEO partial

Drop a file at `<src>/partials/seo.html` (or `seo-jsonld.html` for just the structured-data part). Site overrides win over the theme's copy.
