---
title: Themes
summary: The twelve themes that ship in the box — what each one is for and which to pick.
weight: 40
---

Juicer bundles twelve themes in the `themes/` directory of the
repository. They're all hand-rolled CSS, zero-framework, with a light
and a dark palette, and tuned for a specific shape of site. (juicerblog,
juicercafe and juicerchurch have no switch between the two: they are
light [until the site changes that](/reference/theming/).) They are
installed with juicer, in `share/juicer/themes`; to use one on your own
site, [copy it](/getting-started/installation/#adding-a-theme) or fetch
it with `juicer theme add` (each theme's section shows the commands).
Both ways take `juicercommon` too, which all of them share.

The shared theming model — palette tokens, `customCSS`, the
file-replacement override pattern — lives in
[Reference → Theming](/reference/theming/) and applies to every bundled
theme; that page says which tokens each one uses.

## Which one do I want?

| If your site is mostly…                                  | Use…                                              |
|----------------------------------------------------------|---------------------------------------------------|
| Technical docs — sidebar nav, on-this-page rail, search  | [juicerdocs](/themes/juicerdocs/)                 |
| A blog — dated posts, author bylines, tag/year archives  | [juicerblog](/themes/juicerblog/)                 |
| Long-form prose / study notes — essays, footnotes, math  | [juicerstudy](/themes/juicerstudy/)               |
| A product / SaaS landing page                            | [juicerlanding](/themes/juicerlanding/)           |
| An image-first portfolio or case-study site              | [juicerportfolio](/themes/juicerportfolio/)       |
| A photo-first gallery — the work *is* the photos         | [juicergallery](/themes/juicergallery/)           |
| A backlink-driven wiki / Zettelkasten                    | [juicerwiki](/themes/juicerwiki/)                 |
| A recipe site — ingredients, methods, schema.org Recipe  | [juicercook](/themes/juicercook/)                 |
| A podcast — audio player, RSS enclosures, subscribe strip | [juicerpodcast](/themes/juicerpodcast/)           |
| A café, restaurant, or small-business site               | [juicercafe](/themes/juicercafe/)                 |
| A church / ministry / faith-community site               | [juicerchurch](/themes/juicerchurch/)             |
| Generated API reference from a codebase's doc comments   | [juicerapi](/themes/juicerapi/)                   |

## What each section covers

Every theme section in this group documents the same three layers:

- **Overview** — what the theme ships with, when to pick it, when to
  pick something else.
- **Configuration** — every `site.toml` key the theme reads, every
  `[<theme>]` palette token, every per-page frontmatter knob.
- **Demo site** — a live demo rendered with the theme itself. The
  deploy pipeline builds each demo (sources live under
  `docs/demos/<theme>/`) into `/themes/<theme>/demo/`, so the leaf
  serves the rendered demo at that URL. The exception is juicerdocs
  — this docs site is built with juicerdocs, so the juicerdocs Demo
  site leaf points back at `/`.
