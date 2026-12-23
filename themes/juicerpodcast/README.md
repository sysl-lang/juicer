# juicerpodcast

Audio-first blog / podcast theme for [juicer](https://github.com/sysl-lang/juicer). Each episode is a markdown file with an `audio:` path — the page embeds a native `<audio>` player, the Atom feed emits a `<link rel="enclosure">` for it, and a schema.org `PodcastEpisode` JSON-LD block ships in the head.

## Shape

- **Episodes are flat or sectioned by season.** `content/ep-01.md` or `content/season-1/ep-01.md`.
- **Hero artwork + audio player + show notes** is the episode page shape.
- **Home page** — a root `_index.md` with `layout: home` lists every episode with a `date:`, newest first.
- **Atom feed enclosures** for feed readers. Apple Podcasts asks for RSS 2.0, which juicer does not write. Frontmatter `audio:`, `audioType:`, `audioLength:` drive the enclosure attributes.
- **Subscribe strip** — `[[juicerpodcast.subscribe]]` in `site.toml` populates the home-page subscribe buttons.

## Frontmatter

```yaml
---
title: Episode 12 — Talking to Claude
date: 2024-04-01
audio: /audio/ep12.mp3
audioType: audio/mpeg
audioLength: 18347281        # bytes — read with `ls -l audio/ep12.mp3`
duration: PT42M30S           # ISO 8601 — shown on the episode card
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
url   = "/feed.xml"
```
