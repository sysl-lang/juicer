---
title: Configuration
summary: site.toml keys juicerchurch reads, per-page frontmatter for sermons / events / ministries, and the [juicerchurch] palette table.
weight: 10
---

juicerchurch reads its configuration from three places:

- A small set of **top-level site keys** (the same ones every juicer theme uses, plus a few church-specific ones for services / visit info).
- A namespaced **`[juicerchurch]` table** for theme-specific palette + sizing overrides.
- **Per-page frontmatter** for sermons, events, ministries, and photo albums.

## Quick example

A minimal `site.toml` that produces a credible parish site:

```toml
title    = "St. Stephen's Parish"
tagline  = "Anglican community, Riverdale."
author   = "St. Stephen's Parish"
baseURL  = "https://example.com"
theme    = "juicerchurch"

calendarMonths = 6
eventsSection  = "events"

[visit]
address = "120 River St"
city    = "Toronto"
state   = "ON"
zip     = "M4M 2P3"
mapURL  = "https://maps.example.com/ststephens"

[[services]]
name = "Said Eucharist (BCP)"
day  = "Sun"
time = "8:00 AM"

[[services]]
name = "Sung Eucharist"
day  = "Sun"
time = "10:30 AM"
note = "Childcare for ages 0–4."

[[services]]
name = "Evening Prayer"
day  = "Wed"
time = "7:00 PM"

[[authors]]
id   = "ann"
name = "Ann Keller"
role = "Rector"

[[authors]]
id   = "mara"
name = "Mara Sanderson"
role = "Food bank coordinator"

[juicerchurch]
brand     = "#2c5282"   # muted blue
fontSerif = "'Source Serif 4', Georgia, serif"
```

A typical sermon page (`content/sermons/2024-12-24-christmas-eve.md`):

```markdown
---
title: "On Comfort, and Why It Comes from a Manger"
layout: sermon
date: 2024-12-24
author: ann
scripture: "Isaiah 9:2–7; Luke 2:1–14"
audioURL: "/audio/2024-12-24.mp3"
audioDuration: "23:14"
summary: A meditation on Christmas Eve, on what comfort means and where it comes from.
---

The transcript or summary body goes here.
```

A typical ministry page (`content/ministries/food-bank.md`):

```markdown
---
title: Riverdale Food Bank
layout: ministry
leader: mara
meets: "Saturdays, 10am–noon"
contact: "foodbank@ststephens.example"
---

The ministry's narrative — who, what, why, how to get involved.
```

## Top-level keys

| Key                | Type        | Default | Notes |
|--------------------|-------------|---------|-------|
| `title`            | `String`    | `"Untitled"` | Brand text in topbar + footer; `<title>` element. |
| `tagline`          | `String`    | unset   | Italic subtitle next to the brand. |
| `author`           | `String`    | `"Unnamed"` | Footer copyright. |
| `baseURL`          | `String`    | `"http://localhost:8080"` | Standard juicer key. |
| `theme`            | `String`    | required | Set to `"juicerchurch"`. |
| `favicon`          | `String`    | unset   | Path to a favicon. |
| `hideJuicerCredit` | `Boolean`   | `false` | Set `true` to remove the "Built with juicer" line. |
| `customCSS`        | `[String]`  | unset   | Site stylesheets loaded *after* the theme CSS. |
| `eventsSection`    | `String`    | `"events"` | Section name juicer treats as events; populates `.site.events` and `.site.calendar`. See [Configuration → Calendar / events features](/reference/config/#calendar--events-features). |
| `calendarMonths`   | `Int`       | `12`    | Months of calendar grid `.site.calendar` pre-computes. |
| `visit`            | `Object`    | unset   | `{address?, city?, state?, zip?, mapURL?, welcome?}`. The address and the map are in the footer of every page. `welcome` is what the home page says to newcomers: see [below](#the-panel-for-newcomers). |
| `services`         | `Array`     | unset   | Regular weekly services: `[[services]]` rows of `{name, day, time, note?}`. Surfaced below the home page's hero and in the footer; `note` is on the home page only. Without `services` neither is there. |
| `authors`          | `Array`     | unset   | `[[authors]]` rows — preachers, ministry leaders and staff, with a card for each on the team page: `{id, name, role?, bio?, avatar?, email?, links?}`. |
| `authorsPath`      | `String`    | `"/authors/"` | Where the team page is. The topbar's "Team" links to it. |

### What the theme links to

The topbar, the footer and the buttons of the home page lead to pages at these addresses, and a link is there only if your site has the page: `/visit/`, `/sermons/`, `/events/`, `/calendar/`, `/ministries/`, `/photos/`, `/beliefs/` and `/contact/`. "Team" is there when `[[authors]]` has anyone in it. In a site with several languages, what counts is the page in the reader's language. For other links, put a `partials/topbar.html` of your own in the site.

### The panel for newcomers

`welcome` in `[visit]` is what the "First time visiting?" panel at the end of the home page says, in Markdown that fits in a paragraph. Without it there is no panel. Its buttons lead to `/visit/` and `/contact/`, if the site has them.

```toml
[visit]
welcome = "We'd love to meet you. Come as you are; there is coffee after the service."
```

## Palette + token overrides — `[juicerchurch]`

All optional. Anything you don't set keeps the sage-green defaults.

| Key                | CSS variable     | Default | Notes |
|--------------------|------------------|---------|-------|
| `brand`            | `--brand`        | `#5b7a52` | Rules and borders, date chips, events on the calendar grid. |
| `brandStrong`      | `--brand-strong` | `#3f5739` | Headings; links under the pointer. |
| `brandSoft`        | `--brand-soft`   | `#e8eee3` | Subtle tinted backgrounds. |
| `accent`           | `--accent`       | `#a0522d` | Links, scripture references, the hero button. |
| `leaf`             | `--leaf`         | `#65a30d` | The edge of recurring events on the home page. A deeper shade of it: their labels in the lists, their ground on the calendar grid, and the far end of the "First time visiting?" panel. |
| `brandDark`        | `--brand`, dark        | `#8eb085` | |
| `brandStrongDark`  | `--brand-strong`, dark | `#b3cba9` | |
| `brandSoftDark`    | `--brand-soft`, dark   | `rgba(142, 176, 133, 0.18)` | |
| `accentDark`       | `--accent`, dark       | `#d28968` | |
| `leafDark`         | `--leaf`, dark         | `#84cc16` | |
| `fontSans`         | `--font-sans`    | system sans-serif stack | UI / nav face. |
| `fontSerif`        | `--font-serif`   | `"Iowan Old Style", "Source Serif Pro", …` | Body text, headings, sermon titles. |
| `fontMono`         | `--font-mono`    | `"SF Mono", "Menlo", …` | Code. |
| `measure`          | `--measure`      | `38rem` | Prose column max-width. |
| `gutter`           | `--gutter`       | `1.5rem` | Outer padding around content blocks. |
| `radiusLg`         | `--radius-lg`    | `0.625rem` | Large border-radius. |
| `logo`             | —                | unset | Path of a picture shown before the site's name in the topbar. |
| `darkMode`         | —                | `false` | Whether readers can have the dark palette. |

The site is light for everyone unless you set `darkMode = true`. Every page then follows the reader's system, and the topbar has a button that switches between light and dark. The reader's choice is remembered in the browser. Printed pages are always light.

In light mode `brand`, `brandStrong`, `accent` and `leaf` are [a deeper shade where they are the colour of words](/reference/theming/#words-in-the-light-colours) or the ground under them, if the colour itself is too pale to read.

Where you set a light colour and not its `Dark` one, dark mode has a [lighter shade of yours](/reference/theming/#dark-mode-from-the-light-colours), and `brandSoft` a thin tint of its hue.

## Per-page frontmatter

### Sermon pages

Sermons are dated, single-author posts that opt into the sermon
layout. They live under `content/sermons/` and surface on the
sermon archive page.

| Key             | Type     | What |
|-----------------|----------|------|
| `layout`        | `String` | `sermon`. The sermon-archive page uses `layout: sermon-archive`. |
| `title`         | `String` | Sermon title. |
| `date`          | ISO      | Shown on the sermon and in the archive. The home page's "Latest sermon" is the newest with a date. |
| `author`        | `String` | Single preacher ID — references `[[authors]]` in `site.toml`. |
| `scripture`     | `String` | Scripture reference text (`"Isaiah 9:2–7; Luke 2:1–14"`). Rendered in a tagged block above the title. |
| `audioURL`      | `String` | Path or absolute URL to an audio file (mp3/m4a). Theme injects an `<audio>` element. |
| `audioDuration` | `String` | Display duration (`"23:14"`). Shown under the audio control and in the archive. |
| `videoURL`      | `String` | Address of a video that can be put in a frame, such as `https://www.youtube-nocookie.com/embed/<id>`; YouTube's `watch?v=` addresses cannot. The player is shown only on a sermon without `audioURL`. |
| `videoDuration` | `String` | Display duration, under the video and in the archive. |
| `series`        | `String` | (Engine feature.) The archive groups the sermons by series — Advent, Lent, etc. — and a sermon lists the others of its own. |
| `seriesOrder`   | `Int`    | The sermon's number in its series. |
| `summary`       | `String` | Short blurb under "Latest sermon" on the home page. |

### Event pages

Event pages live in the `eventsSection` (default `events`), whose
`_index.md` has `layout: event-list`.

| Key             | Type       | What |
|-----------------|------------|------|
| `layout`        | `String`   | `event`. |
| `date`          | ISO string | Required for an event to surface in `.site.events`. |
| `eventTime`     | `String`   | Display time (`"7 PM"`, `"6:30–8 PM"`). |
| `eventLocation` | `String`   | Address or named location. |
| `recurring`     | `String`   | `"weekly"` for weekly recurrence. Expands onto every matching weekday in `.site.calendar`. |
| `recurringDay`  | `String`   | Day name for recurrence. Defaults to the start date's day of week. |
| `photos`        | `[Object]` | Photos, `{src, caption?, alt?}`, shown on the event's page. |

### Ministry pages

| Key       | Type      | What |
|-----------|-----------|------|
| `layout`  | `String`  | `ministry`. |
| `title`   | `String`  | Ministry name. |
| `summary` | `String`  | Line under the name. |
| `leader`  | `String`  | ID of the leader in `[[authors]]`, whose name, role and avatar are shown. A name that is not an ID there shows nothing. |
| `meets`   | `String`  | Display string for meeting cadence (`"Saturdays, 10am–noon"`). |
| `contact` | `String`  | Email address. It is made a `mailto:` link. |

### Photo albums

Same as juicercafe — `layout: album` for one album's photos,
`layout: photo-album` for the `_index.md` of the photos section, which
has a card for each album.

### Calendar page

A page with `layout: calendar`, at `content/calendar.md`, shows
`.site.calendar`, one grid for each month. The topbar and the home page
link to `/calendar/` when it is there.

An event stands in its day with its time and up to three lines of its
title. The whole title is on the event's own page, and is shown under the
pointer. On a narrow screen the time is left out.

## Going beyond config

Drop a file with the same path under your own site to override anything in the theme — this is the ordinary [theme overlay](/concepts/themes/) pattern:

| You want to change…   | Override at… |
|-----------------------|--------------|
| The topbar            | `<src>/partials/topbar.html` |
| The footer            | `<src>/partials/footer.html` |
| The home page         | `<src>/layouts/_default/home.html` |
| The calendar grid     | `<src>/partials/month-grid.html` |
| The photo grid        | `<src>/partials/photo-grid.html` |
| The 404 page          | `<src>/layouts/_default/404.html` |
| Custom CSS            | `<src>/static/site.css` (and list it under `customCSS` in `site.toml`) |

Site files **always** win over theme files, so overrides are a one-file-at-a-time operation — no forking the theme.

## SEO

Every juicer theme ships a shared SEO partial (`partials/seo.html`) that emits the standard meta block: description (with site-level fallback), canonical link, author meta, robots `noindex`, OpenGraph + Twitter cards (via the `ogTags` builtin), Atom feed discovery, and theme-specific JSON-LD. The engine separately writes `sitemap.xml` and `robots.txt`.

### Site-wide keys

```toml
description = "Trinity Community Church — Sunday services at 9 and 11, Wednesday Bible study at 7."
ogImage     = "/og/sanctuary.jpg"

robots   = true
noindex  = false
disallow = ["/admin/"]

# Optional: Church JSON-LD on the homepage. Subtype of PlaceOfWorship —
# helpful for Google Maps Knowledge Panel.
[church]
phone   = "+1-555-0100"
address = "412 Maple Street, Springfield IL 62701"
image   = "/img/sanctuary.jpg"
```

### Per-page frontmatter

```yaml
---
title: The Sermon on the Mount
summary: A one-sentence dek for search results and OG cards.
date: 2026-04-12
author: pastor-rob
image: /img/sermons/sermon-on-mount.jpg
ogTitle: A snappier social headline
ogDescription: Tightened for socials
noindex: true   # excluded from sitemap, JSON-LD suppressed, <meta robots> emitted
---
```

### Structured data emitted

| Page | Schema |
|------|--------|
| Root section | `WebSite` (+ `Church` when `[church]` is set in `site.toml`) |
| Dated non-section page | `Article` (with author / image / dateISO) |
| Any page with ancestors | `BreadcrumbList` |

`noindex: true` suppresses ALL JSON-LD on that page.

### Overriding the SEO partial

Drop a file at `<src>/partials/seo.html` (or `seo-jsonld.html` for just the structured-data part). Site overrides win over the theme's copy.
