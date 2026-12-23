---
title: juicerpodcast
summary: Audio-first blog / podcast theme. Native HTML5 audio player per episode, Atom feed with <link rel="enclosure"> entries, PodcastEpisode JSON-LD, subscribe-strip.
weight: 100
---

`juicerpodcast` turns juicer into a podcast's website. Each episode is a markdown file with an `audio:` path in frontmatter — the page embeds a native `<audio controls>` player, the Atom feed emits a `<link rel="enclosure">` for it, and a schema.org `PodcastEpisode` JSON-LD block ships in the head.

It lives at `themes/juicerpodcast/` in the juicer repo:

```bash
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicercommon
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicerpodcast
```

…and set `theme = "juicerpodcast"` in `site.toml`. The [Demo site](./demo/) — Echo Chamber, a fictional weekly interview show with four episodes — is the canonical example.

The feed is Atom. Apple Podcasts [asks for RSS 2.0](https://podcasters.apple.com/support/823-podcast-requirements) with tags of its own, which juicer does not write: to be listed there, a show needs an RSS feed from elsewhere, such as its audio host.

## What's in the box

An episode is a single markdown file with an `audio:` path in frontmatter. The home page, a root `_index.md` with `layout: home`, is a vertical list of cards, one for every page with a `date:`, newest first (artwork on the left, title + summary + inline audio player on the right). Subscribe buttons sit above the list; an RSS icon sits in the topbar.

- **Audio-first home page** — every episode card has an inline `<audio>` player so listeners can sample without leaving the index.
- **Native HTML5 audio** — no JS framework, no third-party player. Works in every browser, on every device.
- **Atom feed enclosures** — juicer's feed generator emits `<link rel="enclosure">` per entry that declares `audio:` in frontmatter, so a feed reader that knows enclosures can fetch the episode.
- **`PodcastSeries` + `PodcastEpisode` JSON-LD** — schema.org structured data for richer search / podcast directory results.
- **Subscribe strip** — `[[juicerpodcast.subscribe]]` in `site.toml` populates the home-page subscribe buttons (Apple Podcasts, Overcast, Spotify, RSS, etc.).
- **Show notes, mentions, transcript** — frontmatter `links:` renders as a "Mentioned" list; `transcript:` renders inside a `<details>` collapsible below it.
- **Episode prev/next nav** at the bottom of each episode.
- **Light + dark mode** — deep indigo / coral aesthetic. It follows the reader's system until the reader uses the switch in the topbar.

## Frontmatter

```yaml
---
title: Episode 12 — Talking to Claude
date: 2024-04-01
audio: /audio/ep12.mp3
audioType: audio/mpeg
audioLength: 18347281        # bytes — `ls -l audio/ep12.mp3` to find it
duration: PT42M30S           # ISO 8601 — shown next to the date, as written
guest: Alice Author
image: /img/ep12-art.jpg
summary: A conversation about writing with an AI partner.
tags: [interview, writing]
links:
  - { label: "Alice's site", url: "https://example.com" }
transcript: |
  > Sara: Welcome to the show.
  >
  > Alice: Thanks, glad to be here.
---

Show notes go in the markdown body.
```

`audio:`, `audioType:`, and `audioLength:` are the three keys the Atom feed enclosure reads. `audio:` and `audioType:` also drive the JSON-LD `associatedMedia` block, and `audioLength:`, the file size in bytes, is shown beside the download link. Without `audioType` or `audioLength`, the enclosure is written without its `type` or `length`.

## When to pick juicerpodcast vs juicerblog

**juicerblog** is for written posts. A post with `audio:` has its enclosure in the Atom feed there too, but the page has no player, no episode JSON-LD and no download link.

**juicerpodcast** is for audio-led content. The audio file is the entity; the show notes are the metadata. Pick this if you publish podcasts; pick juicerblog if you publish written posts that sometimes link to audio.
