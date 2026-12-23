---
title: Frontmatter
summary: Every YAML key juicer (and the bundled themes) read from a page's frontmatter.
weight: 25
---

The YAML block at the top of every content file. Juicer reads a
fixed set of keys; everything else passes through to templates as
`.page.<key>`. This page catalogues the **engine-level** keys (read
by juicer itself) and points at the theme-specific keys (read by
one bundled theme each, documented under that theme's section).

```markdown
---
title: Hello, World
date: 2024-03-12
tags: [intro, meta]
summary: A short description used in list pages and OpenGraph tags.
draft: false
---

The body of the page goes here.
```

## Engine-level keys

These are read by juicer itself.

### Page identity

| Key      | Type     | What |
|----------|----------|------|
| `title`  | `String` | Page title. Write one on every page: without it `.page.title` is absent. Feeds then use the file's name. |
| `summary`| `String` | Explicit page summary. Auto-derived from a `<!--more-->` marker or the first paragraph (capped at 30 words) when absent. |
| `layout` | `String` | Override the default layout. For a single page, `file` is the default; for `_index.md`, `folder`. Setting `layout: home` (etc.) renders the page through `_default/home.html` instead. A layout that does not exist stops the build. |
| `headingShift` | `Int` | How far the page's Markdown headings are moved down, in place of the site's `headingShift`: a whole number from -5 to 5. |

### Publishing & visibility

| Key      | Type                          | What |
|----------|-------------------------------|------|
| `date`   | ISO-8601 string or YAML date  | Publication date. Three input shapes recognized: `2024-03-12T10:30:00Z` (with offset), `2024-03-12T10:30:00` (local, assumed UTC), `2024-03-12` (date only, midnight UTC). Anything else is a warning, and the page has no date. |
| `draft`  | `Boolean`                     | When `true`, the page is excluded from the build unless `--drafts` is passed. Drafts are invisible to TOC, sitemap, search index, and section listings. It must be `true` or `false`, without quotes; anything else is an error. |
| `noindex` | `Boolean`                    | When `true`, the page is left out of the sitemap, and the bundled themes ask search engines not to list it. It must be `true` or `false`, as `draft` must. |
| `static` | `Boolean`                     | Mark a page as **non-post** even though it lives in a posts-style section. Excluded from `.site.posts`, `.site.pagesByYear`, and the `dateArchives` pages. The archives of its tags and authors still list it. Used for about/colophon/contact pages on a blog. |

```yaml
---
title: Big announcement
date: 2024-12-25T09:00:00Z
draft: false
---
```

```yaml
---
title: About this site
static: true
---
```

[= note =]
**The `date` rule:** only pages with **explicit** `date:`
frontmatter are included in `.site.posts`, `.site.pagesByYear`,
and `dateArchives` output (`_index.md` and `static: true` pages never are), and only they have a date in templates.
Where pages are ordered by date, those without one come last, by
their path. The time at which a file was last changed is used for
nothing but `:year`, `:month` and `:day` in a permalink pattern.
[= /note =]

### Taxonomy

| Key          | Type                       | What |
|--------------|----------------------------|------|
| `tags`       | `String` or `[String]`     | Tags for the post. A single string is auto-wrapped to a one-element list. Generates `/tags/<slug>/` archive pages (gated on a `tag-page.html` layout existing). |
| `categories` | `String` or `[String]`     | A second taxonomy axis. Same slugification and archive pattern but at `/categories/<slug>/`. Use one, the other, or both. |

```yaml
---
title: Functional programming in Scala 3
tags: [scala, functional, language]
categories: tutorials
---
```

Slugification: lowercase → ASCII-fold (`café` → `cafe`) → runs of
non-alphanumerics → `-`. So `"Functional Programming"` becomes
`functional-programming`.

### Ordering

| Key            | Type     | What |
|----------------|----------|------|
| `weight`       | `Int`    | Explicit sort position within a section. Lower weights sort first. Pages without a weight come after weighted pages. |
| `sortBy`       | `String` | (on section `_index.md`) Override the site-wide [`sortBy`](/reference/template-data/#page-ordering), the order of the section's pages. One of `"date"`, `"title"`, `"weight"`. It is for this section and not for those in it, unless it is in `cascade`. |
| `paginate`     | `Int`    | (on section `_index.md`) Override the site-wide `paginate` slice size. |

### Authors

| Key       | Type           | What |
|-----------|----------------|------|
| `author`  | `String`       | Single author ID — references an `id` in `[[authors]]` in `site.toml`. Singular shorthand for `authors: [<id>]`. |
| `authors` | `[String]` or `String` | Multiple author IDs; it wins over `author:`. When both `author:` and `authors:` are absent, `.page.author` is `null` and `.page.authors` is the empty list. |

```yaml
---
title: A co-authored post
authors: [ed, alice]
---
```

Author IDs that don't match any `[[authors]].id` fall through to a
stub `{id: "<typo>"}` record so templates don't fail. There is no archive
for such an ID, and where the site has a registry the build warns of it.

### Series

| Key            | Type     | What |
|----------------|----------|------|
| `series`       | `String` | Series name. Pages with the same `series:` value (case-sensitive) form an ordered group. |
| `seriesOrder`  | `Int`    | Position within the series. Pages without `seriesOrder` sort by `date` ascending after the ordered pages, and those without a date last. |

```yaml
---
title: OS Internals, Part 1
series: OS Internals
seriesOrder: 1
---
```

### Aliases (redirects)

| Key       | Type                  | What |
|-----------|-----------------------|------|
| `aliases` | `String` or `[String]`| Old URLs that should redirect to this page. Each generates a static HTML stub at the old URL with a `<meta http-equiv="refresh">` to the canonical URL. |

```yaml
---
title: Setting up a Scala 3 project
aliases:
  - /old-blog-name/setting-up-scala/
  - /2023/setting-up/
---
```

An alias is an address from the top of the site. `/old-url/`, `/old-url`
and `old-url` are the same one, written to `old-url/index.html`; one that
ends in `.html`, such as `/old.html`, is that file. An alias at the
address of another page is an error.

### Events

These keys are read on pages in the `eventsSection` (default
`events`) — the section juicer treats as the source of calendar
events.

| Key            | Type     | What |
|----------------|----------|------|
| `recurring`    | `String` or `Boolean` | `"weekly"`, or `true`, for a weekly recurring event. The event expands onto every matching weekday in `.site.calendar`. |
| `recurringDay` | `String` | Day name (`"Monday"`, …, `"Sunday"`) for the recurrence. Defaults to the start date's day of week when absent. |

```yaml
---
title: Tuesday Coffee
date: 2024-03-12T09:00:00
recurring: weekly
recurringDay: Tuesday
---
```

### Photos

| Key      | Type                                | What |
|----------|-------------------------------------|------|
| `photos` | `[String]` or `[{src, caption?, alt?}]` | Photos for the page. Aggregated site-wide into `.site.photos` (sorted by page date desc). |

```yaml
---
title: Picnic in the park
date: 2024-06-12
photos:
  - "/img/picnic-01.jpg"
  - { src: "/img/picnic-02.jpg", caption: "The pie table", alt: "A long folding table loaded with summer pies" }
---
```

### OpenGraph / social cards

These override defaults that the `ogTags` template helper otherwise
computes from `.page.title`, `.page.summary`, `.page.image`, etc.

| Key             | Type     | What |
|-----------------|----------|------|
| `description`   | `String` | The OpenGraph and Twitter description when there is no `ogDescription`; used before `summary`. |
| `image`         | `String` | Default page image — used by `og:image` and as a card thumbnail by themes that show one. |
| `ogTitle`       | `String` | Override the page title in OpenGraph and Twitter card tags. |
| `ogDescription` | `String` | Override the description in OpenGraph and Twitter card tags. |
| `ogImage`       | `String` | Override the image in OpenGraph and Twitter card tags. |

```yaml
---
title: A long, descriptive, SEO-targeted post title
summary: A long summary tuned for the page's own list rendering.
ogTitle: A short, punchy title for social cards
ogDescription: A different summary that fits in a card preview.
ogImage: /img/posts/short-title-card.png
---
```

### Computed (not set by you)

These fields appear on `.page.<key>` in templates but are not read
from frontmatter — they're set by juicer during build, over anything the
page has under the same name:

| Key                  | What |
|----------------------|------|
| `permalink`          | Canonical absolute URL — `https://example.com/posts/the-post/`. |
| `relPermalink`       | Site-relative URL — `/posts/the-post/` (the name is Hugo's). |
| `url`                | Same as `relPermalink`. |
| `lang`               | The page's language, from its directory; empty in a site with one language. |
| `dateISO`            | `2024-03-12T00:00:00Z` (only when `date:` is set). |
| `dateLong`           | `March 12, 2024` (only when `date:` is set). |
| `dateShort`          | `2024-03-12` (only when `date:` is set). |
| `slug`               | URL stem (last path segment). |
| `wordCount`          | Rendered-body word count. |
| `readingTime`        | `ceil(wordCount / 200)` minutes, floor 1 for non-empty pages. |
| `isSection`          | `true` for `_index.md` pages. |
| `parent`, `ancestors`| Section's `_index` record, then root → parent chain. |
| `next`, `prev`       | The pages before and after in reading order: a section's index, its pages, then its subsections, and on into the next section. In a section with `sortBy: date`, the newer and the older post. |
| `pages`, `subsections`| (`_index.md` only) Children of the section. |
| `series` (block)     | `{name, pages, prev, next, index, total}` — populated when the page declares a `series:`. |

The full `.page` reference, including these, lives in
[Template data → `.page`](/reference/template-data/#page).

## Cascade — inherited frontmatter

A section's `_index.md` may declare a `cascade:` map; every key inside it is inherited by every descendant page that doesn't set the same key in its own frontmatter. This lets a section establish defaults — author, layout, license, custom flags — without repeating them on every page.

```yaml
# content/posts/_index.md
---
title: Posts
cascade:
  author: ed
  tone: editorial
  license: CC-BY
---
```

Every page under `/posts/` has `ed` as its author, `.page.tone = "editorial"` and `.page.license = "CC-BY"`. A specific post can override any of them:

```yaml
# content/posts/guest-piece.md
---
title: Guest piece
author: alice    # overrides the cascaded "ed"
---
```

### Resolution rules

- **The page's own frontmatter wins** over any cascade value.
- **Nearer ancestors win** over farther ancestors. Root `_index.md`'s cascade is the weakest; a deeply-nested section's cascade overrides everything above it.
- **A section's cascade does NOT apply to its own `_index.md`.** Cascade declares defaults for *descendants*, not for the declaring page itself. The section's own `_index.md` only inherits cascades from sections above it.
- **Sections inherit cascade from ancestor sections.** A nested section's `_index.md` picks up cascades from every ancestor section, then merges its own (own wins).
- **Missing / empty cascade is a no-op.** Pages without any cascade in their ancestor chain see exactly the frontmatter they wrote.

### What can be cascaded

Any frontmatter key the engine or a theme reads. Useful candidates:

- `author` / `authors` — section-wide attribution.
- `layout` — force every page in a section through a specific template (e.g. `layout: project` across a portfolio section).
- `tags` / `categories` — section-wide taxonomy; a page's own list replaces the inherited one.
- `noindex` — keep a whole section out of the sitemap and out of search engines. Like `draft`, it must be `true` or `false`, without quotes; anything else is an error.
- Custom keys consumed by your theme — `tone`, `region`, `license`, …

Less useful (but legal) to cascade: `date`, `title`, `summary` — these are intrinsically per-page and rarely benefit from a default. There's no enforcement; cascade is a blanket mechanism and the author is responsible for picking keys that make sense to inherit.

## Theme-specific frontmatter

The bundled themes recognize their own frontmatter keys on top of
the engine surface. Those are documented per theme:

| Theme                | What it reads on top |
|----------------------|----------------------|
| [juicerblog](/themes/juicerblog/configuration/#per-page-frontmatter) | `static`, `layout: home`/`archive`, `series` |
| [juicerstudy](/themes/juicerstudy/configuration/#per-page-frontmatter) | `toc`, `summary` (as lead), `minutes`, `splash`, `heroTitle`, `heroHighlight`, `heroSuffix`, `heroImage`, `heroImageAlt`, `heroImageCaption` |
| [juicerlanding](/themes/juicerlanding/configuration/#per-page-frontmatter) | `layout: home`, `summary` (as subtitle) |
| [juicerportfolio](/themes/juicerportfolio/configuration/#per-project-frontmatter) | `layout: project`, `year`, `tagline`, `role`, `client`, `tools`, `category`, `hero`, `heroAlt`, `caption`, `gallery`, `link` |
| [juicerdocs](/themes/juicerdocs/configuration/) | `editURL`, `splash`, `heroTitle`, `heroHighlight`, `heroSuffix` |
| [juicerapi](/themes/juicerapi/configuration/#page-frontmatter) | `layout: api-index`/`api-module`, `module`, `version`, `package`, `coordinate`, `requires`, `since` |
| [juicercafe](/themes/juicercafe/configuration/#per-page-frontmatter) | `layout: menu`/`menu-section`/`event`/`event-list`/`album`/`photo-album`/`working`, `items`, `eventTime`, `eventLocation` |
| [juicerchurch](/themes/juicerchurch/configuration/#per-page-frontmatter) | `layout: sermon`/`sermon-archive`/`ministry`/`calendar`/`event`/`event-list`/`album`/`photo-album`, `scripture`, `audioURL`, `audioDuration`, `videoURL`, `videoDuration`, `eventTime`, `eventLocation`, `leader`, `meets`, `contact` |
| [juicercook](/themes/juicercook/configuration/#per-recipe-frontmatter) | `servings`, `prepTime`, `cookTime`, `totalTime`, `imageAlt`, `category`, `cuisine`, `ingredients`, `instructions` |
| [juicergallery](/themes/juicergallery/configuration/#per-page-frontmatter-gallery-sections) | `cover`, `coverAlt` |
| [juicerpodcast](/themes/juicerpodcast/configuration/#per-episode-frontmatter) | `audio`, `audioType`, `audioLength`, `duration`, `guest`, `imageAlt`, `links`, `transcript` |
| [juicerwiki](/themes/juicerwiki/configuration/#per-note-frontmatter) | Engine-level keys only |

## Any other key

Anything you write in frontmatter that juicer doesn't read is
exposed on `.page.<key>` for templates to use. So adding a custom
field is just a matter of writing it:

```yaml
---
title: Cherry pie
yield: 8 servings
prepTime: 45 min
cookTime: 1 h 10 min
---
```

```squiggly
<dl>
  <dt>Yield</dt><dd>{{ .page.yield }}</dd>
  <dt>Prep time</dt><dd>{{ .page.prepTime }}</dd>
  <dt>Cook time</dt><dd>{{ .page.cookTime }}</dd>
</dl>
```
