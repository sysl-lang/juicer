# juicerpodcast

Audio-first blog / podcast theme for [juicer](https://github.com/sysl-lang/juicer). Each episode is a markdown file with an `audio:` path — the page embeds a native `<audio>` player, the podcast feed has it as an episode, and a schema.org `PodcastEpisode` JSON-LD block ships in the head.

## Shape

- **Episodes are flat or sectioned by season.** `content/ep-01.md` or `content/season-1/ep-01.md`.
- **Hero artwork + audio player + show notes** is the episode page shape.
- **Home page** — a root `_index.md` with `layout: home` lists every episode with a `date:`, newest first.
- **Podcast feed** — `[podcast]` in `site.toml` makes `/podcast.xml`, the RSS 2.0 feed that Apple Podcasts, Spotify and the other directories ask for.
- **Subscribe strip** — `[[juicerpodcast.subscribe]]` in `site.toml` populates the home-page subscribe buttons.

## Frontmatter

```yaml
---
title: Talking to Claude
episode: 12
date: 2024-04-01
audio: /audio/ep12.mp3
duration: PT42M30S           # or 42:30 — "42 min" on the episode card
guest: Alice Author
image: /img/ep12-art.jpg
summary: A conversation with Alice Author about writing with an AI partner.
tags: [interview, writing]
links:
  - { label: "Alice's site", url: "https://example.com" }
  - { label: "The book we discussed", url: "https://example.com/book" }
---

Show notes go in the markdown body. A `transcript:` key, in markdown,
is shown folded away below them.
```

## site.toml palette overrides

```toml
[juicerpodcast]
brand        = "#2b1f4a"   # deep indigo
brandStrong  = "#160d2d"
accent       = "#e36e5b"   # coral
brandDark    = "#d5cdec"   # the same two in dark mode
accentDark   = "#ff8e7a"

# Subscribe-strip buttons
[[juicerpodcast.subscribe]]
label = "Apple Podcasts"
url   = "https://podcasts.apple.com/..."

[[juicerpodcast.subscribe]]
label = "RSS"
url   = "/podcast.xml"
```

## The podcast feed

```toml
[podcast]
language = "en"
category = "Society & Culture > Documentary"
cover    = "/img/cover.jpg"      # square, 1400 to 3000 pixels a side
explicit = false
```

The title, the author and the description are those of the site. The cover is on the home page too, unless `[juicerpodcast]` has one of its own.
All the keys are in juicer's [configuration reference](https://juicer.build/reference/config/).
