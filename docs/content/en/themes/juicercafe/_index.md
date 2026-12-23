---
title: juicercafe
summary: The bundled small-business theme — café, restaurant, neighborhood spot. Hours widget, menu sections, photo albums, events, "we're working on it" cards.
weight: 60
---

`juicercafe` is the small-business sibling to the rest of the
bundled themes. It's at `themes/juicercafe/` in the juicer
repo, so a clone comes with it out of the box. To use it on your
own site, copy the directory or run:

```bash
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicercommon
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicercafe
```

…and set `theme = "juicercafe"` in your `site.toml`. See the
[Demo site](./demo/) page for a live demo — a fictional café
("Stratus Coffee") — exercising every section on this page.

## What's in the box

The unit of content is a **place** — a café, a small restaurant,
a roastery, a wine bar, a neighborhood shop. The home page is a
hero + hours widget + featured menu + upcoming events + photo strip;
the rest of the site (menu, events, photos, "working from here")
branches off from there.

- **Warm-paper aesthetic** with an espresso-brown brand color and a
  serif heading face. Reads more like a neighborhood newsletter
  than a marketing site.
- **A light and a dark palette** in CSS custom properties. With
  `darkMode = true` the site follows the reader's system and has a
  button to switch: see [Configuration](./configuration/).
- **Hours widget** on the home page (when `[[hours]]` is defined) —
  lists the day-of-week schedule from `site.toml`. The footer has the
  same hours on every page.
- **Menu sections** (`layout: menu` + `layout: menu-section`) —
  each section is a markdown page with frontmatter `items: [...]`;
  the menu layout assembles them into the full menu.
- **Events list** (`layout: event-list` + `layout: event`) —
  reuses the engine's `.site.events` curated list, including
  weekly recurring events.
- **"Working from here"** page (`layout: working`) — a card with the
  wi-fi, the outlets, the quiet hours and the like from `[working]` in
  `site.toml`, above the page's own text. Its `summary` is a panel on
  the home page.
- **Photo albums** (`layout: photo-album` + `layout: album`) — a card
  for each album of the photos section, and a page for each with a grid
  of its `photos:`. The home page has the six latest photos of the
  whole site.
- **Visit block** — address, city, state, zip, and an optional
  map URL — on the home page, and in the footer of every page.
- **Team pages** from the author registry — a card for each person,
  and a page for each with what they wrote.
- **404 page**.

## When to use it (and when not to)

Use juicercafe if you're shipping a small-business site where the
day-to-day questions are "are you open right now?", "what's on the
menu?", "where do I park?", and "what's the next event?"

Pick something else if you want:

- **Multi-page docs** — that's [juicerdocs](/themes/juicerdocs/).
- **A blog** with author archives and dated posts — that's
  [juicerblog](/themes/juicerblog/).
- **A product landing** with hero + features + pricing CTA — that's
  [juicerlanding](/themes/juicerlanding/).
- **A church or community site** with sermons, ministries, and a
  calendar grid — that's [juicerchurch](/themes/juicerchurch/), which
  shares the events / photos / hours conventions but adds
  sermon-archive specific layouts.
- **A portfolio** — that's [juicerportfolio](/themes/juicerportfolio/).

## What this section covers

The page below documents every site.toml key, every per-page
frontmatter knob, and every `[juicercafe]` palette token the
theme reads. The shared theming model (palette / customCSS / file
replacement layers) is in [Theming](/reference/theming/) and applies
identically to juicercafe.
