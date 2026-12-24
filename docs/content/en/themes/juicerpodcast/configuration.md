---
title: Configuration
summary: site.toml keys juicerpodcast reads, per-episode frontmatter, the [juicerpodcast] palette table, and the subscribe-strip.
weight: 10
---

juicerpodcast reads its configuration from three places:

- A small set of **top-level site keys**.
- A namespaced **`[juicerpodcast]` table** for palette + fonts + logo + show artwork + the subscribe strip.
- **Per-episode frontmatter** — `audio:`, `duration:`, `image:`, etc.

## Quick example

```toml
title    = "Echo Chamber"
tagline  = "A weekly conversation with one interesting person"
author   = "Sara Lindholm"
baseURL  = "https://echochamber.example"
theme    = "juicerpodcast"

[[topnav]]
label = "Episodes"
url   = "/"

# The podcast feed. The cover is on the home page too.
[podcast]
language = "en"
category = "Society & Culture > Personal Journals"
cover    = "/img/show-cover.jpg"
explicit = false

[[juicerpodcast.subscribe]]
label = "Apple Podcasts"
url   = "https://podcasts.apple.com/..."

[[juicerpodcast.subscribe]]
label = "RSS"
url   = "/podcast.xml"
```

An episode (`content/ep01.md`):

```markdown
---
title: "Pilot"
episode: 1
date: 2024-03-25
audio: /audio/ep01.mp3
duration: PT24M02S
image: /img/ep01.jpg
summary: The pilot episode.
tags: [meta]
---

Show notes go here.
```

And a root index that opts into the home page's hero and episode list (`content/_index.md`):

```markdown
---
title: Echo Chamber
layout: home
---

Optional intro shown in the hero.
```

## Top-level keys

| Key                | Type        | Default | Notes |
|--------------------|-------------|---------|-------|
| `title`            | `String`    | `"Untitled"` | Show name. |
| `tagline`          | `String`    | unset   | Show tagline (in the topbar and under the hero title); appended to `<title>` when the page title equals the site title. |
| `description`      | `String`    | unset   | `<meta name="description">` of a page without a summary. Also the show's description in the podcast feed and in `PodcastSeries`. |
| `author`           | `String`    | `"Unnamed"` | Host name: footer copyright, author of the feeds and of the `PodcastSeries`. |
| `baseURL`          | `String`    | `"http://localhost:8080"` | Standard juicer key. |
| `theme`            | `String`    | required | Set to `"juicerpodcast"`. |
| `favicon`          | `String`    | unset   | Path to a favicon. |
| `hideJuicerCredit` | `Boolean`   | `false` | Set `true` to remove the "Built with juicer" footer line. |
| `topnav`           | `[[topnav]]` | unset  | Topbar nav entries, `{label, url}`. |
| `links`            | `[[links]]` | unset   | Footer link entries, `{label, url}`. |
| `sortBy`           | `String`    | `"weight"` | Order of the episodes on a season's page. Set it to `"date"` for the newest first, and for "Previous" and "Next" under an episode to be the one before it and the one after it in time. The home page, the tag pages and the feed are by date whatever it says. |
| `customCSS`        | `[String]`  | unset   | Site stylesheets loaded *after* the theme CSS. |
| `feeds`            | `Boolean`   | `true`  | Set `false` to disable the Atom feeds entirely, and with them the topbar's RSS icon, unless there is a podcast feed for it to lead to. |

## Per-episode frontmatter

| Key            | Type     | What |
|----------------|----------|------|
| `title`        | `String` | Required. |
| `date`         | `String` | Needed for the episode to be on the home page, which is ordered by it. Also needed to be in the podcast feed, as the time it came out. |
| `weight`       | `Int`    | Place on a season's page, the lowest first. Episodes without one come after, in the order of `sortBy`. |
| `audio`        | `String` | What makes a page an episode: required for the home page, the audio player, the podcast feed and the JSON-LD. Absolute URL or site-relative path. |
| `audioType`    | `String` | MIME type — `audio/mpeg` (mp3), `audio/x-m4a` (m4a). With `[podcast]` it is known by the file's extension. |
| `audioLength`  | `Int`    | The recording's size in bytes, shown beside the download link. With `[podcast]` it is read from a file that is in the site. |
| `duration`     | `String` | `PT42M30S`, `42:30`, or seconds. Readers see "42 min", or "1 h 5 min"; the JSON-LD has it in ISO 8601. Anything else is shown as you write it, and is not in the JSON-LD. |
| `guest`        | `String` | Shown in the meta line of the episode's page as "with" and the name. |
| `image`        | `String` | Episode artwork. Without it the card shows a ▶ sign, and the episode's page no picture. |
| `imageAlt`     | `String` | Alt text for the artwork on the episode's page. Falls back to the title. |
| `summary`      | `String` | Card summary, line under the title, `<meta name="description">`, JSON-LD description. Without it there is no line under the title, and the others are taken from the start of the show notes. |
| `links`        | `List`   | `{label, url}` entries shown as "Mentioned". |
| `transcript`   | `String` | Markdown string — rendered inside a `<details>` collapsible below the show notes and links. |
| `tags`         | `List`   | Drives `/tags/<slug>/` archives. |

Every page that is not a section's `_index.md` has this layout, an about page too. Only the text of one with `audio:` is under a "Show notes" heading, and only such a page is on the home page and in the podcast feed; the Atom feed has them all. "Previous" and "Next" at the bottom go through the pages of the site [in reading order](/reference/template-data/#page-ordering); with `sortBy = "date"`, those of a dated page go through the dated pages of its section, from the oldest to the newest.

## The feeds

`[podcast]` in `site.toml` makes `/podcast.xml`, the feed for [Apple Podcasts](https://podcasters.apple.com/support/823-podcast-requirements), Spotify and the other directories. It has every page with `audio:` and a `date:`. The [configuration reference](/reference/config/) has all its keys and what it reads of an episode.

Then the topbar's RSS icon leads to it, each page's `<head>` has a `<link rel="alternate" type="application/rss+xml">` for it, and it is the `webFeed` of the JSON-LD.

`/feed.xml` is the Atom feed for feed readers. It has every page of the site that is not a section's `_index.md`, with the recording of one with `audio:` as an enclosure; a season's section has a feed of its own, `/season-1/feed.xml`.

## `[juicerpodcast]` palette + subscribe overrides

```toml
[juicerpodcast]
brand        = "#2b1f4a"
brandStrong  = "#160d2d"
accent       = "#e36e5b"
brandDark    = "#d5cdec"
accentDark   = "#ff8e7a"
cover        = "/img/show-cover.jpg"
fontSans     = "'Inter', system-ui, sans-serif"

# Subscribe-strip buttons on the home page
[[juicerpodcast.subscribe]]
label = "Apple Podcasts"
url   = "https://podcasts.apple.com/..."
```

| Key           | Default                  | What |
|---------------|--------------------------|------|
| `brand`       | `#2b1f4a`                | Headings, the show's name, subscribe buttons. |
| `brandStrong` | `#160d2d`; dark `#ffffff` | Links and the RSS icon under the pointer. |
| `accent`      | `#e36e5b`                | The line under a link that is under the pointer, and the play mark of an episode without a picture. A deeper shade of it: links, the RSS icon, subscribe buttons under the pointer. |
| `brandDark`   | `#d5cdec`                | `brand` in dark mode. |
| `accentDark`  | `#ff8e7a`                | `accent` in dark mode. |
| `fontSans`    | system sans-serif stack  | All text, headings included. |
| `cover`       | that of `[podcast]`      | Show artwork, in the home page's hero and the `PodcastSeries` JSON-LD. |
| `logo`        | unset                    | Path of a picture shown before the show's name in the topbar. |
| `subscribe`   | unset                    | `{label, url}` entries, the buttons in the home page's hero. |

In light mode `brand`, `brandStrong` and `accent` are [a deeper shade where they are the colour of words](/reference/theming/#words-in-the-light-colours) or the ground under them, if the colour itself is too pale to read.

Where you set a light colour and not its `Dark` one, dark mode has a [lighter shade of yours](/reference/theming/#dark-mode-from-the-light-colours). The key for `brandStrong` is `brandStrongDark`.

Nothing in the theme has the colour of `brandSoft` or `leaf`, or the face of `fontSerif`. For a stylesheet of your own, `brandSoft` sets `--brand-soft` (`#e2dded`; dark `rgba(213, 205, 236, 0.16)`) and `fontSerif` sets `--font-serif` (`'Iowan Old Style', Georgia, serif`).
