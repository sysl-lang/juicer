---
title: juicerpodcast
summary: Audio-first blog / podcast theme. Native HTML5 audio player per episode, an RSS feed for Apple Podcasts and the other directories, PodcastEpisode JSON-LD, subscribe-strip.
weight: 100
---

`juicerpodcast` turns juicer into a podcast's website. Each episode is a markdown file with an `audio:` path in frontmatter — the page embeds a native `<audio controls>` player, the podcast feed has it as an episode, and a schema.org `PodcastEpisode` JSON-LD block ships in the head.

It lives at `themes/juicerpodcast/` in the juicer repo:

```bash
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicercommon
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicerpodcast
```

…and set `theme = "juicerpodcast"` in `site.toml`. The [Demo site](./demo/) — Echo Chamber, a fictional weekly interview show with four episodes — is the canonical example.

To be listed in Apple Podcasts, Spotify and the other directories, add a [`[podcast]` table](/reference/config/) to `site.toml` and give them the address of the feed it makes, `/podcast.xml`.

## What's in the box

An episode is a single markdown file with an `audio:` path in frontmatter. The home page, a root `_index.md` with `layout: home`, is a vertical list of cards, one for every page with `audio:` and a `date:`, newest first (artwork on the left, title + summary + inline audio player on the right). Subscribe buttons sit above the list; an RSS icon sits in the topbar.

- **Audio-first home page** — every episode card has an inline `<audio>` player so listeners can sample without leaving the index.
- **Native HTML5 audio** — no JS framework, no third-party player. Works in every browser, on every device.
- **Podcast feed** — with `[podcast]` in `site.toml`, juicer writes `/podcast.xml`, the RSS 2.0 feed that the directories ask for. The theme links to it in the head, the topbar and the JSON-LD.
- **`PodcastSeries` + `PodcastEpisode` JSON-LD** — schema.org structured data for richer search / podcast directory results.
- **Subscribe strip** — `[[juicerpodcast.subscribe]]` in `site.toml` populates the home-page subscribe buttons (Apple Podcasts, Overcast, Spotify, RSS, etc.).
- **Show notes, mentions, transcript** — frontmatter `links:` renders as a "Mentioned" list; `transcript:` renders inside a `<details>` collapsible below it.
- **Episode prev/next nav** at the bottom of each episode.
- **Light + dark mode** — deep indigo / coral aesthetic. It follows the reader's system until the reader uses the switch in the topbar.

## Frontmatter

```yaml
---
title: Talking to Claude
episode: 12
date: 2024-04-01
audio: /audio/ep12.mp3
duration: PT42M30S           # or 42:30 — "42 min" next to the date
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

`audio:` is all that an episode needs beside its `date:`. With `[podcast]`, juicer reads the size of a recording that is in the site from the file, and tells its type by the extension; the size is shown beside the download link. For a recording hosted elsewhere give its size in bytes in `audioLength:`, and its type in `audioType:` if the address does not end in an extension such as `.mp3`.

## When to pick juicerpodcast vs juicerblog

**juicerblog** is for written posts. A post with `audio:` has its enclosure in the Atom feed there too, but the page has no player, no episode JSON-LD and no download link.

**juicerpodcast** is for audio-led content. The audio file is the entity; the show notes are the metadata. Pick this if you publish podcasts; pick juicerblog if you publish written posts that sometimes link to audio.
