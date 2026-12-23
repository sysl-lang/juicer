---
title: juicerlanding
summary: The bundled single-page product / SaaS landing theme — a stack of sections driven by site.toml, slate / indigo palette, no JavaScript framework.
weight: 70
---

`juicerlanding` is the landing-page sibling to [juicerdocs](/themes/juicerdocs/) and [juicerblog](/themes/juicerblog/). It's bundled with the juicer repo at `themes/juicerlanding/`, so a clone of juicer comes with it out of the box. To use it on your own site, copy the directory or run:

```bash
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicercommon
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicerlanding
```

…and set `theme = "juicerlanding"` in your `site.toml`. See the [Demo site](./demo/) page for a live demo — a fictional privacy-analytics product ("Tally") — exercising every section on this page.

## What's in the box

A **single-page** product theme: one `_index.md` with `layout: home`, and the sections of the page are assembled from blocks in `site.toml`. Each section is its own partial, gated on its own data block, so a site that doesn't ship (say) testimonials simply doesn't render that section — no skeletons, no empty headings.

- **Slate / indigo palette** signalling privacy-tech / developer-tools, distinct from juicerdocs's teal-and-sage docs warmth.
- **Light + dark mode** driven by `[data-theme="dark"]` overrides on CSS custom properties; pre-paint apply script in `<head>` prevents the white flash on dark.
- **Theme-toggle button** in the topbar (and a GitHub icon link if you set `repoURL`).
- **Sticky topbar** with backdrop blur, optional nav links (`[[topnav]]`), optional call-to-action button on every page (`[topbarCta]`). The links are left out on screens narrower than 960px, and the button on those narrower than 560px.
- **Conditional section stack** — nine sections, fixed order, each silently omitted if its block in `site.toml` is absent. (The order is the theme's; site authors don't need to know it.)
- **Native `<details>` accordion** for the FAQ — no JS, browser handles open/close.
- **Pricing tier highlight** — set `featured = true` on one row of `[[pricing]]` and that column gets the badge + ring + scale-up treatment.
- **Code-snippet frame** with the three-traffic-light header and an optional language chip — used by the hero (install one-liner) and the standalone code section.
- **Four-column footer** driven by `[[footerColumns]]` — brand blurb auto-generated from `title` + `tagline`, and you supply the link columns.
- **Generic `file.html` and `folder.html`** for secondary pages (changelog, privacy, about, /blog/) — same prose treatment as the rest of the bundled themes.
- **404 page** with a plain header of its own. It has the theme's style sheet, but not your palette, your `customCSS`, or dark mode.

## When to use it (and when not to)

Use juicerlanding if you're shipping an indie SaaS, an open-source library with a marketing front, a CLI / dev-tool that needs a homepage, or anything where the front page is doing most of the conversion work and the rest of the site (`/docs/`, `/changelog/`, `/blog/`) is supporting content rather than the main attraction.

Pick something else if you want:

- **Multi-page reference.** That's [juicerdocs](/themes/juicerdocs/) — left rail, right TOC rail, prev/next nav, the whole docs apparatus.
- **A blog or essay site.** That's [juicerblog](/themes/juicerblog/) — long-form prose treatment, author bylines, dated post archives.
- **A community / location site** (church, cafe, group). That's [juicerchurch](/themes/juicerchurch/) or [juicercafe](/themes/juicercafe/) — recurring events, hours widgets, places-to-find-us cards.

## What this section covers

The page below documents every section block, the frontmatter of a page, and every `[juicerlanding]` palette token the theme reads from `site.toml`. The shared theming model (palette / customCSS / file-replacement layers) is in [Theming](/reference/theming/) and applies to juicerlanding identically to the other themes.
