---
title: Configuration
summary: site.toml keys juicercafe reads, per-page frontmatter for menus / events / albums, and the [juicercafe] palette table.
weight: 10
---

juicercafe reads its configuration from three places:

- A small set of **top-level site keys** (the same ones every juicer theme uses, plus a few café-specific ones for hours / visit info).
- A namespaced **`[juicercafe]` table** for theme-specific palette + sizing overrides.
- **Per-page frontmatter** for menus, events, photo albums, and the "working from here" page.

## Quick example

A minimal `site.toml` that produces a credible café page:

```toml
title    = "Magpie & Pearl"
tagline  = "Coffee, pastry, books — Lawrence Park."
author   = "Magpie & Pearl"
baseURL  = "https://example.com"
theme    = "juicercafe"

[visit]
address = "240 King St E"
city    = "Lawrence Park"
state   = "ON"
zip     = "M4S 1A1"
mapURL  = "https://maps.example.com/magpie"

[[hours]]
day  = "Mon"
open = "07:00"
close = "16:00"

[[hours]]
day  = "Tue"
open = "07:00"
close = "16:00"

# ... (Wed–Fri similar)

[[hours]]
day    = "Sat"
open   = "08:00"
close  = "17:00"

[[hours]]
day    = "Sun"
closed = true

[juicercafe]
brand     = "#9c3022"   # brick red
fontSerif = "'Source Serif 4', Georgia, serif"
```

A typical menu section page (`content/menu/coffee.md`):

```markdown
---
title: Coffee
layout: menu-section
weight: 10
items:
  - { name: "Pour-over", price: "5.00", description: "Single-origin, brewed to order." }
  - { name: "Espresso", price: "3.50", description: "Double shot, in a small cup." }
  - { name: "Cortado", price: "4.50" }
---
```

A typical event page (`content/events/picnic-may.md`):

```markdown
---
title: Spring Picnic
layout: event
date: 2025-05-15T12:00:00
eventTime: "noon–4pm"
eventLocation: "Lawrence Park bandshell"
summary: Annual neighborhood picnic. Bring a side.
---

The full event writeup goes here.
```

## Top-level keys

Standard juicer keys plus a few café-specific ones.

| Key                | Type        | Default | Notes |
|--------------------|-------------|---------|-------|
| `title`            | `String`    | `"Untitled"` | Brand text in topbar + footer; `<title>` element. |
| `tagline`          | `String`    | unset   | Italic subtitle next to the brand in the topbar, and under the title of the home page. |
| `author`           | `String`    | `"Unnamed"` | Footer copyright. |
| `baseURL`          | `String`    | `"http://localhost:8080"` | Standard juicer key. |
| `theme`            | `String`    | required | Set to `"juicercafe"`. |
| `favicon`          | `String`    | unset   | Path to a favicon. |
| `hideJuicerCredit` | `Boolean`   | `false` | Set `true` to remove the "Built with juicer" line in the footer. |
| `customCSS`        | `[String]`  | unset   | Site stylesheets loaded *after* the theme CSS. See [Theming → Layer 2](/reference/theming/). |
| `visit`            | `Object`    | unset   | `{address?, city?, state?, zip?, mapURL?, transit?}` — the place's physical address, on the home page and in the footer of every page. `transit`, a line on how to get there, is on the home page only. |
| `hours`            | `Array`     | unset   | Day-of-week hours: `[[hours]]` rows of `{day, open?, close?, closed?, note?}`. Drives the hours widget on the home page and the footer hours block. Without it neither is there. |
| `openNow`          | `Boolean`   | `false` | The badge of the hours widget: "Open now" when `true`, else "Today's hours below". It is what you set it to when you build; nothing computes it from the hours. |
| `working`          | `Object`    | unset   | What the place offers to people with laptops. See [below](#the-working-table). |
| `authors`          | `Array`     | unset   | `[[authors]]` rows — the team page has a card for each: `{id, name, role?, bio?, avatar?, email?, links?}`. |
| `authorsPath`      | `String`    | `"/authors/"` | Where the team page is. The topbar's "Team" links to it. |

### What the theme links to

The topbar, the footer and the buttons of the home page lead to pages at these addresses, and a link is there only if your site has the page: `/menu/`, `/visit/`, `/working/`, `/events/`, `/photos/`, `/about/` and `/contact/`. "Team" is there when `[[authors]]` has anyone in it. In a site with several languages, what counts is the page in the reader's language. For other links, put a `partials/topbar.html` of your own in the site.

### Hours-row shape

Each `[[hours]]` row describes one day of the week:

| Field    | Type      | Notes |
|----------|-----------|-------|
| `day`    | `String`  | The day as it is to be shown: `Mon`, `Monday`, `Mon–Fri`. |
| `open`   | `String`  | Opening time, shown as you write it: `"07:00"`, `"7:00 AM"`. Needed when not `closed`. |
| `close`  | `String`  | Closing time, likewise. Needed when not `closed`. |
| `closed` | `Boolean` | When `true`, the day shows as "closed" and the hours fields are ignored. |
| `note`   | `String`  | Optional small note, e.g. `"holiday hours"`, `"breakfast only"`. Shown in the hours widget, not in the footer. |

### The `[working]` table

`summary` is what the "Working from here?" panel at the end of the home page says, in Markdown that fits in a paragraph. Without it there is no panel.

```toml
[working]
summary = "Free wi-fi, outlets at the window tables, and nobody minds how long you stay."
outlets = "At the window tables."
```

Each other key is a line of text, and a row of the "Working from here" card on the `layout: working` page. A key you leave out has no row.

| Field        | Row |
|--------------|-----|
| `wifiSSID`   | Name of the wi-fi network. |
| `wifiNote`   | Small note under it; shown only with `wifiSSID`. |
| `outlets`    | Where the power outlets are. |
| `quietHours` | When it is quiet. |
| `calls`      | Rule for phone calls. |
| `groups`     | Rule for groups. |
| `stay`       | How long people may stay. |

## Palette + token overrides — `[juicercafe]`

All optional. Anything you don't set keeps the warm-paper / espresso-brown defaults. The full mapping (which token drives which CSS variable) is documented in [Theming](/reference/theming/) — juicercafe follows the same pattern as the other themes.

| Key                | CSS variable     | Default | Notes |
|--------------------|------------------|---------|-------|
| `brand`            | `--brand`        | `#6f4e37` | "More" links, the "Working from here?" panel, hero button under the pointer. |
| `brandStrong`      | `--brand-strong` | `#4a2c1f` | Headings, site name, prices, hero button, footer background. |
| `brandSoft`        | `--brand-soft`   | `#f0e3d4` | Soft backgrounds: hero, tags, date chips; text of the footer. |
| `accent`           | `--accent`       | `#b08968` | Borders of cards and quotations. A deeper shade of it: links, and the far end of the "Working from here?" panel. A lighter one: footer headings, and the month on an event's page. |
| `leaf`             | `--leaf`         | `#8a9a5b` | The edge of recurring events. A deeper shade of it: their labels, and the "Open now" badge. |
| `brandDark`        | `--brand`, dark        | `#c8a484` | |
| `brandStrongDark`  | `--brand-strong`, dark | `#e6c9a8` | |
| `brandSoftDark`    | `--brand-soft`, dark   | `rgba(200, 164, 132, 0.18)` | |
| `accentDark`       | `--accent`, dark       | `#d4a373` | |
| `leafDark`         | `--leaf`, dark         | `#a3b380` | |
| `fontSans`         | `--font-sans`    | system sans-serif stack | UI / nav face. |
| `fontSerif`        | `--font-serif`   | `"Iowan Old Style", "Source Serif Pro", …` | Body text, headings, brand. |
| `fontMono`         | `--font-mono`    | `"SF Mono", "Menlo", …` | Hours, prices on menu pages, code. |
| `measure`          | `--measure`      | `38rem` | Max-width of the hero's introduction. |
| `gutter`           | `--gutter`       | `1.5rem` | Outer padding around content blocks. |
| `radiusLg`         | `--radius-lg`    | `0.625rem` | Large border-radius (cards, code blocks). |
| `logo`             | —                | unset | Path of a picture shown before the site's name in the topbar. |
| `darkMode`         | —                | `false` | Whether readers can have the dark palette. |

The site is light for everyone unless you set `darkMode = true`. Every page then follows the reader's system, and the topbar has a button that switches between light and dark. The reader's choice is remembered in the browser. Printed pages are always light.

In light mode `brand`, `brandStrong`, `accent` and `leaf` are [a deeper shade where they are the colour of words](/reference/theming/#words-in-the-light-colours) or the ground under them, if the colour itself is too pale to read. `brandStrong` is the ground of the footer, so it is the deepest there.

Where you set a light colour and not its `Dark` one, dark mode has a [lighter shade of yours](/reference/theming/#dark-mode-from-the-light-colours), and `brandSoft` a thin tint of its hue.

## Per-page frontmatter

### Menu pages

The menu has a two-level structure: a `[layout: menu]` page on
`/menu/_index.md` and one `[layout: menu-section]` page per menu
section (`/menu/coffee.md`, `/menu/pastry.md`, …). Each
menu-section page lists its items inline.

| Key       | Type      | What |
|-----------|-----------|------|
| `layout`  | `String`  | `menu` for the menu landing; `menu-section` for each section. |
| `title`   | `String`  | Section heading on the menu page. |
| `weight`  | `Int`     | Sort order of the section within the full menu and on the home page. Lower first. |
| `summary` | `String`  | Line under the section's heading, and on its card on the home page. Without it, the menu and the card have the beginning of the page's text, and the section's own page has that text alone. |
| `items`   | `[Object]`| Items in this section. Each `{name, price, description?, tags?}` — `tags` is a list of short labels, such as `[vegan, "gluten-free"]`. |

The home page shows the first three menu sections as cards.

### Event pages

Event pages live in the `eventsSection` (default `events`), whose
`_index.md` has `layout: event-list`.

| Key             | Type       | What |
|-----------------|------------|------|
| `layout`        | `String`   | `event`. |
| `date`          | ISO string | Required for an event to surface in `.site.events`. |
| `eventTime`     | `String`   | Display time (`"noon–4pm"`, `"7pm–10pm"`). |
| `eventLocation` | `String`   | Address or named location. |
| `recurring`     | `String`   | `"weekly"` for weekly recurrence. Expands the event onto every matching weekday in `.site.calendar`. |
| `recurringDay`  | `String`   | Day name for recurrence. Defaults to the start date's day of week. |
| `photos`        | `[Object]` | Photos of the event, `{src, caption?, alt?}` — they surface on `.site.photos`, and so among the home page's recent photos. |

### Photo album pages

A `[layout: album]` page renders a grid of its own photos; a
`[layout: photo-album]` page, the `_index.md` of the photos section,
has a card for each album in the section, with its first photo as the
cover.

| Key       | Type      | What |
|-----------|-----------|------|
| `layout`  | `String`  | `album` (one album's photos) or `photo-album` (the cards of the albums). |
| `date`    | ISO date  | Shown on the album and on its card. |
| `photos`  | `[Object]`| The album's photos. Each `{src, caption?, alt?}`. |

### "Working from here" page

A `[layout: working]` page, at `content/working.md`, tells people who
come with a laptop what to expect. The card at its top is from
[`[working]`](#the-working-table) in `site.toml`; the page's text is
below it.

| Key       | Type      | What |
|-----------|-----------|------|
| `layout`  | `String`  | `working`. |

The topbar and the footer link to the page at `/working/`, and so does
the home page's panel, whose words are `summary` in `[working]`.

## Going beyond config

Drop a file with the same path under your own site to override anything in the theme — this is the ordinary [theme overlay](/concepts/themes/) pattern:

| You want to change…   | Override at… |
|-----------------------|--------------|
| The topbar            | `<src>/partials/topbar.html` |
| The footer            | `<src>/partials/footer.html` |
| The home page         | `<src>/layouts/_default/home.html` |
| The hours widget      | `<src>/partials/hours-widget.html` |
| The photo grid        | `<src>/partials/photo-grid.html` |
| The 404 page          | `<src>/layouts/_default/404.html` |
| Custom CSS            | `<src>/static/site.css` (and list it under `customCSS` in `site.toml`) |

Site files **always** win over theme files, so overrides are a one-file-at-a-time operation — no forking the theme.

## SEO

Every juicer theme ships a shared SEO partial (`partials/seo.html`) that emits the standard meta block: description (with site-level fallback), canonical link, author meta, robots `noindex`, OpenGraph + Twitter cards (via the `ogTags` builtin), Atom feed discovery, and theme-specific JSON-LD. The engine separately writes `sitemap.xml` and `robots.txt`.

### Site-wide keys

```toml
description = "Hand-pulled espresso and tiny-batch pastries on Elgin Street."
ogImage     = "/og/default.jpg"

robots   = true
noindex  = false
disallow = ["/private/"]

# Optional: LocalBusiness JSON-LD on the homepage. Any subtype works
# (CafeOrCoffeeShop, Restaurant, Bakery — see schema.org/LocalBusiness).
[business]
type    = "CafeOrCoffeeShop"
phone   = "+1-555-0100"
address = "123 Elgin Street, Ottawa, ON K2P 1L4"
image   = "/img/storefront.jpg"
```

### Per-page frontmatter

```yaml
---
title: Espresso 101
summary: A one-sentence dek for search results and OG cards.
image: /img/menu/espresso.jpg
ogImage: /img/menu/espresso-social.jpg
ogTitle: Espresso, explained
ogDescription: Tightened for socials
noindex: true   # excluded from sitemap, JSON-LD suppressed, <meta robots> emitted
---
```

### Structured data emitted

| Page | Schema |
|------|--------|
| Root section | `WebSite` (+ `LocalBusiness` when `[business]` is set in `site.toml`) |
| Non-section page with `date:` | `Article` |
| Any page with ancestors | `BreadcrumbList` |

`noindex: true` suppresses ALL JSON-LD on that page.

### Overriding the SEO partial

Drop a file at `<src>/partials/seo.html` (or `seo-jsonld.html` for just the structured-data part). Site overrides win over the theme's copy.
