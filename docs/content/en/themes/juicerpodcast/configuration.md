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

# Show artwork — used on the home hero and in the PodcastSeries JSON-LD.
[juicerpodcast]
cover = "/img/show-cover.jpg"

[[juicerpodcast.subscribe]]
label = "Apple Podcasts"
url   = "https://podcasts.apple.com/..."

[[juicerpodcast.subscribe]]
label = "RSS"
url   = "/feed.xml"
```

An episode (`content/ep01.md`):

```markdown
---
title: "Ep 01 — Pilot"
date: 2024-03-25
audio: /audio/ep01.mp3
audioType: audio/mpeg
audioLength: 9821330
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
| `description`      | `String`    | unset   | `<meta name="description">` of a page without a summary. Also feeds `PodcastSeries.description`. |
| `author`           | `String`    | `"Unnamed"` | Host name: footer copyright, author of the Atom feed and of the `PodcastSeries`. |
| `baseURL`          | `String`    | `"http://localhost:8080"` | Standard juicer key. |
| `theme`            | `String`    | required | Set to `"juicerpodcast"`. |
| `favicon`          | `String`    | unset   | Path to a favicon. |
| `hideJuicerCredit` | `Boolean`   | `false` | Set `true` to remove the "Built with juicer" footer line. |
| `topnav`           | `[[topnav]]` | unset  | Topbar nav entries, `{label, url}`. |
| `links`            | `[[links]]` | unset   | Footer link entries, `{label, url}`. |
| `sortBy`           | `String`    | `"weight"` | Order of the episodes on a season's page. Set it to `"date"` for the newest first. The home page, the tag pages and the feed are by date whatever it says. |
| `customCSS`        | `[String]`  | unset   | Site stylesheets loaded *after* the theme CSS, except on the tag pages and the 404 page. |
| `feeds`            | `Boolean`   | `true`  | Set `false` to disable the Atom feeds entirely, and with them the topbar's RSS icon (you almost never want this for a podcast). |

## Per-episode frontmatter

| Key            | Type     | What |
|----------------|----------|------|
| `title`        | `String` | Required. |
| `date`         | `String` | Needed for the episode to be on the home page, which is ordered by it. Also drives the feed `<updated>`. |
| `audio`        | `String` | Required for the audio player + Atom enclosure + JSON-LD. Absolute URL or site-relative path. |
| `audioType`    | `String` | MIME type — `audio/mpeg` (mp3), `audio/mp4` (m4a), `audio/ogg`. Feeds the enclosure `type=` attribute. |
| `audioLength`  | `Int`    | Bytes — feeds the enclosure `length=` attribute. Run `ls -l audio.mp3` to find it. Shown beside the download link. |
| `duration`     | `String` | ISO 8601 — `PT42M30S`. Displayed as you write it in the meta line + JSON-LD. |
| `guest`        | `String` | Shown in the meta line of the episode's page as "with" and the name. |
| `image`        | `String` | Episode artwork. Without it the card shows a ▶ sign, and the episode's page no picture. |
| `imageAlt`     | `String` | Alt text for the artwork on the episode's page. Falls back to the title. |
| `summary`      | `String` | Card summary, line under the title, `<meta name="description">`, JSON-LD description. Without it, it is taken from the start of the show notes, which then show twice on the page. |
| `links`        | `List`   | `{label, url}` entries shown as "Mentioned". |
| `transcript`   | `String` | Markdown string — rendered inside a `<details>` collapsible below the show notes and links. |
| `tags`         | `List`   | Drives `/tags/<slug>/` archives. |

Every page that is not a section's `_index.md` has this layout, an about page too: its text is under a "Show notes" heading, and it is an entry in the feed. "Previous" and "Next" at the bottom go through all the pages of a section.

## Atom feed enclosures

juicer's feed generator emits `<link rel="enclosure">` per entry that has frontmatter `audio:` (or `enclosure:`). The element follows RFC 4287 §4.2.7.2 and is to Atom what `<enclosure>` is to RSS 2.0. juicer writes no RSS 2.0 feed, which is what [Apple Podcasts asks for](https://podcasters.apple.com/support/823-podcast-requirements).

```xml
<link rel="enclosure"
      href="https://echochamber.example/audio/ep04.mp3"
      type="audio/mpeg"
      length="18347281"/>
```

`audioType` and `audioLength` are optional but recommended — without them the link still emits, but does not say what the file is or how large. Frontmatter `enclosureType` and `enclosureLength` are accepted as aliases.

`/feed.xml` has every page of the site that is not a section's `_index.md`; a season's section has a feed of its own, `/season-1/feed.xml`.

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
| `brandSoft`   | `#e2dded`; dark `rgba(213, 205, 236, 0.16)` | Sets `--brand-soft`. No rule of the theme uses it; it is there for a stylesheet of your own. |
| `accent`      | `#e36e5b`                | Links, the RSS icon, subscribe buttons under the pointer. |
| `brandDark`   | `#d5cdec`                | `brand` in dark mode. |
| `accentDark`  | `#ff8e7a`                | `accent` in dark mode. |
| `fontSans`    | system sans-serif stack  | All text, headings included. |
| `fontSerif`   | `'Iowan Old Style', Georgia, serif` | Sets `--font-serif`, which no rule of the theme uses either. |
| `cover`       | unset                    | Show artwork, in the home page's hero and the `PodcastSeries` JSON-LD. |
| `logo`        | unset                    | Path of a picture shown before the show's name in the topbar. |
| `subscribe`   | unset                    | `{label, url}` entries, the buttons in the home page's hero. |

The table's colours are written after the theme's stylesheet, so a colour you set holds in dark mode too. If you set `brand` or `accent`, set its dark key as well. `brandStrong` and `brandSoft` have no dark key: choose a value that suits both modes.
