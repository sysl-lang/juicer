---
title: Configuration
summary: site.toml keys juicerlanding reads — top-level chrome keys, the [juicerlanding] palette table, and the nine section blocks that build the home page.
weight: 10
---

juicerlanding reads its configuration from three places:

- A small set of **top-level site keys** (the same ones every juicer theme uses, plus a few landing-specific ones for the topbar / footer).
- A namespaced **`[juicerlanding]` table** for theme-specific palette + sizing overrides.
- A stack of **section blocks** (`[hero]`, `[[features]]`, `[[pricing]]`, etc.) that drive the home page. Each block is independently gated; missing block silently omits the section.

The home layout calls nine section partials in a fixed order: **hero → trust → features → code → showcase → pricing → testimonials → faq → final-cta**. You don't need to think about the order; you just include the blocks for the sections you want.

## Quick example

A minimal `site.toml` that produces a credible landing page. It needs a `content/_index.md` with `layout: home` in its frontmatter beside it: without an `_index.md` there is no home page.

```toml
title    = "My product"
tagline  = "What it does, in eight words or less."
baseURL  = "https://example.com"
theme    = "juicerlanding"

[hero]
headline    = "The headline."
subheadline = "The subheadline that makes the headline land."
primaryCta   = { label = "Start free", url = "/signup/" }
secondaryCta = { label = "View on GitHub", url = "https://github.com/me/it" }

[[features]]
icon  = "⚡"
title = "Fast"
body  = "Less than a kilobyte."

[[features]]
icon  = "🔒"
title = "Private"
body  = "No cookies, no fingerprinting, no consent banners."

[[features]]
icon  = "💰"
title = "Free"
body  = "Self-hosted is free forever, MIT-licensed."

[finalCta]
title = "Ready to ship?"
body  = "Two minutes to install."
primaryCta = { label = "Start free", url = "/signup/" }
```

Adding `[[pricing]]`, `[[testimonials]]`, `[[faqs]]`, `[showcase]`, `[code]`, and `[[trust]]` blocks fills in the rest of the page. The full demo at `docs/demos/juicerlanding/` exercises every section — see [Demo site](demo.md).

## Top-level keys

Standard juicer keys plus a few landing-specific ones. juicerlanding-specific keys are flagged in the right-most column.

| Key                    | Type        | Default | Notes |
|------------------------|-------------|---------|-------|
| `title`                | `String`    | `"Untitled"` | Brand text in topbar + footer; used as `<title>` element. |
| `tagline`              | `String`    | unset   | Appears under the brand in the footer; appended to `<title>` when the page has no title or has the site's. |
| `description`          | `String`    | unset   | The site's description in the structured data of the home page, and `<meta name="description">` of a page that has neither a `summary` nor any text to take one from. |
| `author`               | `String`    | `"Unnamed"` | Footer copyright line. |
| `baseURL`              | `String`    | `"http://localhost:8080"` | Standard juicer key. |
| `theme`                | `String`    | required | Set to `"juicerlanding"`. |
| `repoURL`              | `String`    | unset   | When set, juicerlanding shows a GitHub icon link in the topbar. |
| `favicon`              | `String`    | unset   | Path to a favicon; emitted as `<link rel="icon">` in `<head>`. |
| `hideJuicerCredit`     | `Boolean`   | `false` | Set `true` to remove the "Built with juicer" line in the footer. |
| `customCSS`            | `[String]`  | unset   | Site stylesheets loaded *after* the theme CSS. See [Theming → Layer 2](/reference/theming/#layer-2--customcss-drop-your-own-stylesheet-alongside-the-theme). |
| `topbarCta`            | `Object`    | unset   | `{label, url}` — adds a CTA button to the topbar of every page. Not shown on screens narrower than 560px. |
| `topnav`               | `Array`     | unset   | Topbar nav links: `[[topnav]]` rows of `{label, url}`. Not shown on screens narrower than 960px. **Note:** keyed `topnav` because top-level `nav` is reserved by juicer for table-of-contents config. |
| `footerColumns`        | `Array`     | unset   | Footer link columns: `[[footerColumns]]` rows of `{title, links: [{label, url}]}`. The brand-blurb column is auto-generated. |
| `trustLabel`           | `String`    | `"Trusted by teams at"` | Header line above the trust-bar logos. |

## Palette + token overrides — `[juicerlanding]`

All optional. Anything you don't set keeps the slate / indigo defaults. The full mapping (which token drives which CSS variable) is documented in [Theming](/reference/theming/) — juicerlanding follows the same pattern as the other themes.

| Key                | CSS variable     | Default               | Notes |
|--------------------|------------------|-----------------------|-------|
| `brand`            | `--brand`        | `#4f46e5` (indigo-600) | Primary brand colour — links, primary buttons, the "Most popular" badge, borders of cards under the pointer. |
| `brandStrong`      | `--brand-strong` | `#3730a3` (indigo-800) | Primary buttons and links under the pointer; eyebrow text and inline code; the lower end of the final CTA's gradient. |
| `brandSoft`        | `--brand-soft`   | `#eef2ff` (indigo-50)  | Background of the eyebrow chip, the feature icons, and quotations; hero gradient. |
| `leaf`             | `--leaf`         | `#10b981` (emerald-500) | Checkmark colour in the pricing + code-section bullet lists. |
| `brandDark`        | `--brand` *(dark)* | `#818cf8` (indigo-400) | Lifted indigo for dark-mode backgrounds. |
| `brandStrongDark`  | `--brand-strong` *(dark)* | `#c7d2fe` (indigo-200) | |
| `brandSoftDark`    | `--brand-soft` *(dark)* | `rgba(129,140,248,0.12)` | |
| `leafDark`         | `--leaf` *(dark)* | `#34d399` (emerald-400) | |
| `fontSans`         | `--font-sans`    | Inter stack | Body / UI / heading face. |
| `fontMono`         | `--font-mono`    | JetBrains Mono stack | Code blocks. |
| `measure`          | `--measure`      | unset | Max-width of the prose on secondary pages (`file.html` / `folder.html`). When unset, the prose is as wide as the page's column, which is `56rem` with its gutters. |
| `gutter`           | `--gutter`       | `1.5rem` | Outer padding around content blocks. |
| `radiusLg`         | `--radius-lg`    | `1rem` | Large border-radius (cards, screenshots, code frames). |
| `logo`             | (none)           | unset | Path to a small image; rendered next to the brand name in the topbar + footer. |

Where you set a light colour and not its `Dark` one, dark mode has a [lighter shade of yours](/reference/theming/#dark-mode-from-the-light-colours), and `brandSoft` a thin tint of its hue.

In dark mode the words on a button are dark on a light colour and white on a dark one. The words on the closing band are always dark there, and a `brandDark` or `brandStrongDark` too dark for them is lighter on the band.

Nothing in the theme has the colour of `accent`. It sets `--accent` (`#f59e0b`; dark `#fbbf24`) for your own `customCSS`.

## Section blocks

Each section partial reads its own block. **Missing block = silently omitted**, so an early-stage site can ship with just `[hero]` + `[[features]]` + `[finalCta]`, and add the rest later without changing the layout.

### `[hero]` — the main pitch

```toml
[hero]
eyebrow      = "v1.0 · privacy-first"
headline     = "The headline."
subheadline  = "Subheadline."
codeLang     = "html"
codeSnippet  = "<script src=...></script>"
screenshot   = "/img/screenshots/hero.png"   # alternative to codeSnippet
screenshotAlt = "Dashboard screenshot"

primaryCta   = { label = "Start free", url = "/signup/" }
secondaryCta = { label = "View on GitHub", url = "https://github.com/..." }
```

`codeSnippet` and `screenshot` are mutually exclusive — `codeSnippet` wins if both are set. If neither is set, the copy stands alone on the left. `codeSnippet` is plain text, as is `snippet` in `[code]`: write `<` and `&` as they are, and the theme escapes them. `codeLang`, and `lang` in `[code]`, is written over the code and chooses the [grammar](/concepts/themes/) that colours it, as after the fence of a code block. Without one, or with a language that has no grammar, the code has one colour.

### `[[trust]]` — the social-proof strip

```toml
trustLabel = "Trusted by teams at"     # optional; default shown

[[trust]]
logo = "/img/logos/acme.svg"
alt  = "Acme Corp"
url  = "https://acme.example/"          # optional — wraps the logo in <a>
```

`trustLabel` is a key of the site and not of a table, so it stands above the first `[table]` of `site.toml`.

Logos are rendered greyscale and get their colours back under the pointer; in dark mode they are turned light and stay grey. They are at most 2rem high. Aim for monochrome wordmarks at ~120×40.

### `[featuresHead]` + `[[features]]` — the feature grid

```toml
[featuresHead]
title = "Everything you need, nothing you don't"
body  = "Optional intro paragraph."

[[features]]
icon  = "⚡"            # any emoji, OR the path of a picture: "/img/fast.svg"
title = "Title"
body  = "Body copy."
```

3-up at desktop, 2-up at tablet, 1-up at mobile. An icon that begins with `/`, `http://`, or `https://` is shown as a picture, and any other as it stands; emoji-as-icon is the recommended path because it ships zero asset weight.

### `[code]` — code showcase with bullet list

```toml
[code]
title   = "Track what matters"
body    = "Optional intro paragraph above the bullets."
lang    = "javascript"
snippet = "tally('signup', { plan: 'pro' })"
bullets = [
  "First-party only",
  "Properties aggregated server-side",
  "Same API everywhere",
]
```

Two-column layout — code on one side, copy + checklist on the other.

### `[showcase]` — the screenshot section

```toml
[showcase]
title   = "A dashboard you can read at a glance"
body    = "Body copy."
image   = "/img/screenshots/dashboard.svg"
alt     = "Tally dashboard"
caption = "Optional figcaption under the image."
reverse = true     # flip image to the left, copy to the right
```

`reverse = false` (default) puts copy on the left and image on the right. Set `true` when you've already used the same orientation in `[code]` immediately above and want visual variety.

### `[pricingHead]` + `[[pricing]]` — pricing tiers

```toml
[pricingHead]
title = "Simple pricing"
body  = "Optional intro."

[[pricing]]
tier     = "Free"
price    = "$0"
cadence  = "self-hosted"
tagline  = "One-line subtitle."
features = ["Feature one", "Feature two", "Feature three"]
featured = false
cta      = { label = "Get the source", url = "/docs/install/" }
```

The row marked `featured = true` gets the highlighted column treatment (border, glow, "Most popular" badge, and a scale-up on screens wider than 960px). Order in the file is left-to-right on the page.

### `[testimonialsHead]` + `[[testimonials]]` — quote cards

```toml
[testimonialsHead]
title = "What devs are saying"
body  = "Optional intro."

[[testimonials]]
quote   = "..."
name    = "..."
role    = "..."
company = "..."         # optional
avatar  = "/img/avatars/jane.svg"   # optional
```

3-up at desktop, 1-up on screens narrower than 960px. The avatar is rendered as a 2.5rem circle; SVG initial-badges work well as placeholders before you have real photos.

### `[faqHead]` + `[[faqs]]` — accordion

```toml
[faqHead]
title = "Frequently asked"
body  = "Optional intro."

[[faqs]]
q    = "Question?"
a    = "Answer."
open = true   # optional — render this item open by default
```

Native `<details>`/`<summary>`. No JS. The `<a>` tag inside the answer string works as expected (it's emitted into the page as plain HTML).

### `[finalCta]` — the close

```toml
[finalCta]
title        = "Ready to ship?"
body         = "Two minutes to install."
primaryCta   = { label = "Start free", url = "/signup/" }
secondaryCta = { label = "Read the docs", url = "/docs/" }
```

Indigo-gradient panel with white copy and a primary + ghost button pair. Always render this if you can — it's the last conversion surface before the footer.

## Per-page frontmatter

Most pages on a juicerlanding site are the home page (`layout: home`) and a handful of secondary pages (`layout: file` is the default). The frontmatter knobs:

| Key       | Type     | What |
|-----------|----------|------|
| `layout`  | `String` | `home` for the section-driven landing page, omitted (or `file`) for prose pages, `folder` for section indexes (e.g. `/blog/_index.md`). |
| `title`   | `String` | Heading at the top of a secondary page; also `<title>`. The home `_index.md` should omit this so the page title falls through to `.site.title`. |
| `summary` | `String` | Subtitle under the title of a prose page; also `<meta name="description">` for the page, and its line in the list of its section. Without one there is no subtitle, and the others have the first paragraph of the page. Set `summary: ""` to have none there either. |
| `date`    | `Date`   | Shown under the title in `folder.html` listings. Optional. |
| `weight`  | `Int`    | Place in `folder.html` listings, the lowest first. Pages without one come after, in the order of [`sortBy`](/reference/template-data/#page-ordering), which is by file name unless you set it. |

## SEO

Every juicer theme ships a shared SEO partial (`partials/seo.html`) that emits the standard meta block: description (with site-level fallback), canonical link, author meta, robots `noindex`, OpenGraph + Twitter cards (via the `ogTags` builtin), Atom feed discovery, and theme-specific JSON-LD. The engine separately writes `sitemap.xml` and `robots.txt`.

### Site-wide keys

```toml
description = "The fastest way to ship docs that look like you wrote them yourself."
ogImage     = "/og/hero.png"

robots   = true
noindex  = false                  # set true for staging/preview domains
disallow = ["/private/"]

# Optional: Organization JSON-LD on the homepage. Drives Google's
# Knowledge Panel for the brand.
[organization]
name   = "Juicer Labs"            # defaults to .site.title when omitted
logo   = "/img/logo-square.png"
email  = "hello@juicerlabs.io"
sameAs = ["https://github.com/sysl-lang/juicer", "https://twitter.com/juicerlabs"]
```

### Per-page frontmatter

```yaml
---
title: Pricing
summary: A one-sentence dek for search results and OG cards.
image: /img/og/pricing.png
ogTitle: Snappier headline for socials
ogDescription: Tightened for socials
noindex: true   # excluded from sitemap, JSON-LD suppressed, <meta robots> emitted
---
```

### Structured data emitted

| Page | Schema |
|------|--------|
| Root section | `WebSite` (+ `Organization` when `[organization]` is set in `site.toml`) |
| Any page with ancestors | `BreadcrumbList` |

Landing-page sites usually don't have a "post" surface, so juicerlanding doesn't emit `Article` JSON-LD by default. Add your own via a `<src>/partials/seo-jsonld.html` override if you need it.

`noindex: true` suppresses ALL JSON-LD on that page.

### Overriding the SEO partial

Drop a file at `<src>/partials/seo.html` (or `seo-jsonld.html` for just the structured-data part). Site overrides win over the theme's copy.
