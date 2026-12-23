# juicerwiki

Backlink-driven knowledge-base / Zettelkasten theme for [juicer](https://github.com/sysl-lang/juicer). Built around the `.page.backlinks` feature: every page surfaces every other page that links *to* it, so the connective tissue of a personal wiki is always visible.

## Shape

- **Flat URL scheme.** Notes live as `content/<slug>.md` files, rendered at `/<slug>/`. No deep section hierarchy.
- **Backlinks aside on every note.** Lists thin `{title, url, summary}` records of every page that links here, sorted by referrer title.
- **Tag cloud on the home page** scaled by tag count.
- **Live client-side search** over `search.json` — open with `Cmd/Ctrl-K`, filters notes by a substring of the title, the summary or the body.
- **No tree sidebar.** The wiki is meant to be navigated by following links, not by drilling a folder structure.

## Frontmatter

```markdown
---
title: Distributed Systems
date: 2024-03-12
tags: [computing, theory]
---

Body in markdown. Drop [internal links](/other-note/) liberally — they
populate the linked note's backlinks panel automatically.
```

Only `title` is required. `date` puts a note in the home page's list, the newest first; a note without one is not in it. `tags:` (a list or a single string) drives tag-cloud + tag-archive pages.

## site.toml palette overrides

```toml
[juicerwiki]
brand        = "#3b2c1e"   # the site's name and headings
brandDark    = "#f1e7d6"
accent       = "#7a4a1c"   # links
accentDark   = "#d99a52"
fontSans     = "'Inter', system-ui, sans-serif"
fontSerif    = "'Crimson Pro', Georgia, serif"
```
