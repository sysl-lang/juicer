---
title: Themes
summary: Drop-in skins that ship layouts, partials, shortcodes, and static assets.
weight: 30
---

A juicer theme is a directory under `themes/<name>/` with the same shape as a site:

[= filetree =]
themes/my-theme/
├── layouts/
│   └── _default/
│       ├── baseof.html
│       ├── file.html
│       └── folder.html
├── partials/
│   └── ...
├── shortcodes/
│   └── ...
└── static/
    └── ...
[= /filetree =]

Activate it from `site.toml`:

```toml
theme = "juicerdocs"
```

That's it. Juicer scans the theme directory before the site directory and merges the two — site files **win on key collisions**, so you can override any individual layout, partial, shortcode, or static asset without forking the theme.

## Theme chains

The `theme` key also accepts an array, in which case earlier entries override later ones:

```toml
theme = ["my-overrides", "juicerdocs"]
```

Now `my-overrides/` wins over `juicerdocs/`, which wins over the site itself? No — site always wins. Order is **site > my-overrides > juicerdocs**. This is useful when you want to reuse most of `juicerdocs` but customize, say, the topbar with a tiny overlay theme of your own.

A theme can also pull in other themes itself, by declaring them in its own `theme.toml` — that's how every bundled theme inherits `juicercommon`. The site-level `theme` list and each theme's declared `inherits` are resolved together into one lookup chain, first-wins throughout. [Theme inheritance](/concepts/theme-inheritance/) covers the resolution rules.

[= tip =]
Theme directories live under `themes/` because that's the `themeDir` config key's default. Set `themeDir = ""` if you want themes to live at the site root, or any other path that fits your repo layout.
[= /tip =]

## What a theme can ship

| Subdirectory | What |
|--------------|------|
| `layouts/`   | Templates for the various page kinds (`_default/file.html`, etc.) |
| `partials/`  | Reusable template fragments — called via `{{ partial 'name' . }}` |
| `shortcodes/`| Markdown-callable templates — invoked via `\[= name =]…\[= /name =]` |
| `static/`    | Files copied verbatim into the output tree |
| `data/`      | Data files, which templates read as `.site.data` |
| `i18n/`      | The theme's own words in each language — see [Internationalization](/concepts/i18n/) |
| `grammars/`  | TextMate grammars for highlighting more languages |

Themes do **not** ship content (no `content/` directory inside a theme is ever read), nor do they get top-level "other templates" rendered (HTML templates outside of those directories are always relative to the user's site).

## Picking the right primitive

[= tabs =]
[= tab "Partial" =]
A *partial* is a reusable HTML fragment called from another template. It receives whatever data context you pass in.

```squiggly
{{ partial 'topbar' . }}
{{ partial 'topbar' .page }}
```

Use partials for: page chrome, repeated UI elements, anything you'd factor out of HTML.
[= /tab =]
[= tab "Shortcode" =]
A *shortcode* is a partial called from **inside markdown content**, via the `\[= name =]` syntax. Authors write content with shortcodes inline:

```markdown
\[= note =]
This is a note callout.
\[= /note =]
```

Use shortcodes for: callouts, tabbed examples, embedded media, anything that's content but needs richer HTML than markdown alone provides.
[= /tab =]
[= tab "Layout" =]
A *layout* is the top-level template for a page kind. Juicer picks the right one by name and folder lookup.

Use layouts for: the actual `<html>` skeleton and the per-page-kind structural rules.
[= /tab =]
[= /tabs =]

## Bundled themes

Twelve themes ship in the juicer repo, each tuned for a different shape of
site. Pick the closest match and override individual files from your own
`layouts/` or `static/`:

| Theme              | Where it lives                  | What it's for |
|--------------------|---------------------------------|----------------|
| `juicerdocs`       | `themes/juicerdocs/`       | Documentation sites — sidebar nav, "On this page" rail, callout shortcodes. Powers this site. |
| `juicerblog`       | `themes/juicerblog/`       | Blogs — post lists with pagination, tag/author/date archives, series nav, author bylines, server-side syntax highlighting. |
| `juicerstudy`      | `themes/juicerstudy/`      | Long-form prose — essays, study notes, reading journals, lecture notes. Serif reading column, optional KaTeX math, undated by default. |
| `juicerlanding`    | `themes/juicerlanding/`    | Product / SaaS landing pages — single-page section stack (hero, features, pricing, testimonials, FAQ) driven entirely from `site.toml`. |
| `juicerportfolio`  | `themes/juicerportfolio/`  | Designer / studio portfolios — image-first project grid, per-project hero + meta sidebar + gallery. |
| `juicergallery`    | `themes/juicergallery/`    | Photo galleries — masonry/grid albums, photo cards that open the full picture, captions. |
| `juicercafe`       | `themes/juicercafe/`       | Cafés, small businesses, restaurants — hours widget, menu sections, photo albums, events list. |
| `juicercook`       | `themes/juicercook/`       | Recipe sites — Recipe JSON-LD, recipe cards, ingredient/step layout, print-friendly stylesheet. |
| `juicerchurch`     | `themes/juicerchurch/`     | Churches, ministries — sermon archive, recurring-event calendar grid, ministries section, photo albums. |
| `juicerpodcast`    | `themes/juicerpodcast/`    | Podcasts — episode list, per-episode player + show notes, RSS subscribe links. |
| `juicerwiki`       | `themes/juicerwiki/`       | Personal wikis / digital gardens — backlinks, tag cloud, wiki-style search. |
| `juicerapi`        | `themes/juicerapi/`        | Generated API reference — module headers, symbol indexes, signature blocks, parameter tables. Layered on `juicerdocs` rather than standing alone. |

These twelve all inherit a thirteenth, hidden theme: **`juicercommon`**, the
shared base that holds the partials, shortcodes, and scripts the themes
have in common (the `seo` block, the dark-mode init/toggle scripts, and the
note/tip/warning/tabs/github/… shortcodes). You never select `juicercommon`
directly — each theme's `theme.toml` lists it, or a theme that lists it,
under `inherits`. See [Theme inheritance](/concepts/theme-inheritance/) for
how that resolution works.

The shortcodes work in all twelve, and `juicerdocs`, `juicerstudy` and
`juicerapi` have the styles for them. In the others they are plain HTML: give
their `.juicer-…` classes a look in [a stylesheet of your own](/reference/theming/).

**`juicerapi` is the one that inherits at two levels**, and it is worth knowing
because it is a pattern to copy rather than an oddity. Its `theme.toml` names
`juicerdocs`, which names `juicercommon`, so the chain resolves three deep — and
juicerapi ships no palette, fonts or spacing of its own, only furniture for one
page shape. That is how to add a *section* to a site without adding a second look
to it: inherit the theme already in use and override the little that differs. A
theme that reimplements the chrome instead is how two parts of one site end up
looking unrelated.

Each theme has its own section under [Themes](/themes/) (linked from the
sidebar) with a "what's in the box" overview and a configuration page
that catalogues every `[juicerXxx]` token, top-level chrome key, and
per-page frontmatter convention.

A working demo site lives under `docs/demos/` for every bundled theme but
`juicerdocs`, whose demo is this documentation, in `docs/`
— for instance, `docs/demos/juicerblog/` mirrors `juicerblog`'s feature
matrix, and `docs/demos/juicerlanding/` exercises every section block in
`juicerlanding`. The deploy pipeline builds each demo into
`/themes/<theme>/demo/` so the sidebar's "Demo site" leaf for each theme
serves it live. Start from the closest demo and edit downward:

```bash
juicer serve -s docs/demos/juicerblog
juicer serve -s docs/demos/juicerportfolio
```

## Building your own

Reading through any bundled theme end-to-end is a quick tour of the
conventions. `juicerdocs` shows the most kinds of file a theme can ship
(layouts, partials, words in `i18n/`, Sass, static files), and its
shortcodes are in `juicercommon`; `juicerblog` uses the blog-specific
engine features; `juicerlanding` is the cleanest demo of a page that
assembles itself from `site.toml` blocks.

[= github "sysl-lang/juicer" /=]
