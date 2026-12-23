---
title: Demo site
summary: Echo Chamber — a fictional weekly interview show with four episodes. Showcases the audio player, the podcast feed, subscribe strip, and PodcastEpisode JSON-LD.
weight: 20
---

This page is the placeholder for the live juicerpodcast demo. When the docs site is built and deployed, this URL serves the actual demo rendered with juicerpodcast.

## What the demo exercises

"Echo Chamber" — a fictional weekly long-form interview show with four episodes:

- **Audio player + cover artwork** on every episode page.
- **Audio player on every home-page card** so listeners can sample without leaving the index.
- **Podcast feed** at `/podcast.xml`, the RSS 2.0 feed that Apple Podcasts and the other directories ask for.
- **PodcastEpisode JSON-LD** on every episode page.
- **Subscribe strip** with four buttons: three platforms and the podcast feed.

## Preview locally

```bash
juicer serve -s docs/demos/juicerpodcast
```

## Use it as a template

Copy `docs/demos/juicerpodcast/` into your own project, drop your audio files into `static/audio/`, write each episode as a markdown file with the `audio:` frontmatter, and the rest takes care of itself.
