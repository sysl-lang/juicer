---
title: Demo site
summary: This site (juicer.build) IS the juicerdocs demo — every page you've been reading is rendered with the theme.
weight: 20
---

Unlike the other bundled themes — each of which has its own
demo site under `docs/demos/<theme>/` that the deploy pipeline builds
into `/themes/<theme>/demo/` — **juicerdocs has no separate demo
source.** This site, [juicer.build](/), is built with juicerdocs. Every
page you've been reading is the live theme.

## What this site demonstrates

The juicerdocs theme rendering against real-world content — dozens
of markdown pages in two languages, nested sections, shortcodes,
search backed by `/search.json`, the right-rail "On this page"
TOC, mobile sidebar overlay, light + dark mode driven by the topbar
toggle, syntax highlighting done when the site is built.

[← Back to the home page](/) and read around the docs to see every
juicerdocs feature in context. Or, if you want a quick tour:

- **[Hero treatment + feature-card grid](/)** — the home page.
- **[Sidebar nav with arbitrary nesting depth](/themes/)** — the
  Themes section ships three levels (Themes → juicerblog →
  Configuration) and the recursive partial supports more.
- **[Right-rail TOC](/concepts/blogging/)** — every page with
  headings gets the auto-highlighting "On this page" rail.
- **[Code blocks with copy buttons + language chips](/getting-started/quickstart/)** —
  the "Copy" button flashes "Copied!" on success.
- **[Shortcodes in use](/reference/shortcodes/)** — the catalogue
  page shows most of the shortcodes rendered beside their source.

## Use it as a template

The source for juicer.build lives at `docs/` in the [juicer
repository](https://github.com/sysl-lang/juicer), with the themes
beside it. The shape:

```
docs/
├── site.toml             # site config
├── content/              # this entire docs tree, a directory for each language
└── demos/                # per-theme demo sources (built separately)
themes/
├── juicercommon/         # what the themes share
└── juicerdocs/           # the theme itself
```

Strip the existing `content/` tree, replace it with your own, and
point `[juicerdocs] logo` at your wordmark. `themeDir` in `site.toml`
says where the themes are, and `languages` which directories
`content/` has. The companion
[Configuration](configuration.md) reference catalogues every
site.toml key, palette token, and per-page frontmatter knob the theme
reads.
