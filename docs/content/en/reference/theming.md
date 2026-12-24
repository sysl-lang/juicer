---
title: Theming
summary: Per-site overrides for theme colours, fonts, sizing, and layout — without forking the theme.
weight: 50
---

The [bundled themes](/themes/) are designed so a site can rebrand and
retune them without touching theme source. There are three layers of
override — use whichever fits the change you want to make.

## Layer 1 — palette and token overrides via `[juicerXxx]`

Each theme reads a `[juicerXxx]` table from `site.toml` (where `Xxx`
is the theme's name) and emits an inline `<style>` block in
`<head>`. (juicerapi, which is built on juicerdocs, reads
`[juicerdocs]`.) CSS custom properties get overridden for the light
palette, the dark one (`[data-theme="dark"]`) or both. The bundled CSS file is unchanged
across every site that uses the theme — only the small inline block
differs.

This is the cheapest, fastest theming layer — use it for colour
adjustments, font swaps, prose-column widening.

### Palette tokens (all themes) {#palette-tokens-all-four-themes}

| Key            | CSS variable     | What |
|----------------|------------------|------|
| `brand`        | `--brand`        | Primary brand colour. Hero accents, link underlines, focus rings. |
| `brandStrong`  | `--brand-strong` | Darker variant for emphasised text + headings on light bg. |
| `brandSoft`    | `--brand-soft`   | Tinted background for active states, badges, pull quotes. |
| `accent`       | `--accent`       | Secondary accent colour (often warm) for CTAs and highlights. |
| `leaf`         | `--leaf`         | Tertiary "alive / fresh" colour — recurring-event chips, success states. |

Every theme takes all five, but some have no use for one: juicergallery
shows only `accent`; juicerlanding and juicerportfolio don't use
`accent`, juicercook and juicerpodcast don't use `brandSoft`, and of
these and juicerwiki only juicerlanding uses `leaf`. Each theme's page has
the ones it uses.

For each light token there is a dark variant: `brandDark`,
`brandStrongDark`, `brandSoftDark`, `accentDark`, `leafDark`. The dark
palette is used while `<html>` has `data-theme="dark"`, and never on
paper. `juicerblog`, `juicercafe` and `juicerchurch` are light only until
their table has `darkMode = true`.

### Words in the light colours

On a light screen, borders and other shapes have a colour as you set it. Where
it is the colour of words, or the background of light words, a colour too pale
to read becomes a deeper shade of the same hue. A colour that is deep already
stays as it is. This goes for:

| Theme                                    | Deeper as words |
|------------------------------------------|-----------------|
| juicercafe, juicerchurch, juicerblog     | `brand`, `brandStrong`, `accent`, `leaf` |
| juicerpodcast, juicercook                | `brand`, `brandStrong`, `accent` |
| juicerportfolio                          | `brand`, `brandStrong` |
| juicergallery                            | `accent` |

The other themes have your colour in every place, so give them one that can be
read on a light page.

The shades follow a stylesheet of yours that sets `--accent` as well as the key.
They are variables too, `--brand-deep`, `--brand-strong-deep`, `--accent-deep`
and `--leaf-deep`, so to have your own colour for words, whatever it is, set
those:

```css
:root { --accent-deep: var(--accent); }
```

Paper has the colours as you set them, and so have browsers from before CSS
relative colours (Chrome 119, Safari 16.4, Firefox 128).

### Dark mode from the light colours

Set `brand` alone, and dark mode has a lighter shade of it, which keeps
its hue and can be read on the dark ground. The same goes for the other
four:

| You set                   | Dark mode has |
|---------------------------|---------------|
| `brand`, `accent`, `leaf` | the colour at an OKLCH lightness of at least 0.78 |
| `brandStrong`             | the colour at a lightness of at least 0.87 |
| `brandSoft`               | a thin tint of its hue, as it is a background |

A strong colour loses some of its strength on the way. One that is light
already stays as it is.

In dark mode the words on the buttons of juicerlanding and juicerpodcast are
dark on a light colour and white on a dark one, wherever you set it. The words
on juicerlanding's closing band are always dark there, so a `brandDark` or
`brandStrongDark` too dark for them is lighter on the band.

A `Dark` key takes the place of the shade, and so does a
`:root[data-theme="dark"]` rule in a stylesheet of yours. Browsers from before
CSS relative colours (Chrome 119, Safari 16.4, Firefox 128) show the
theme's own dark colour. A token that you set in neither form keeps the
theme's own in both modes.

A page printed from dark mode has the light palette. Put the dark rules of a
stylesheet of yours in `@media screen { … }`, as the themes do, or they are
for paper too:

```css
@media screen {
  :root[data-theme="dark"] { --bg: #101418; }
}
```

### Typography tokens

| Key         | CSS variable    | What |
|-------------|-----------------|------|
| `fontSans`  | `--font-sans`   | Body / UI sans stack |
| `fontSerif` | `--font-serif`  | Serif stack (every theme but juicerdocs, juicerapi, juicerlanding and juicerpodcast, which are sans-only) |
| `fontMono`  | `--font-mono`   | Code / monospace stack |

Pass a full CSS font stack including fallbacks — e.g.
`fontSans = "'Inter', system-ui, sans-serif"`.

### Sizing tokens

The chrome-sizing surface differs by theme — each exposes the tokens
it actually uses.

For every theme but `juicerdocs`, `juicerapi` and `juicerstudy`
(`juicerwiki` uses `gutter` alone):

| Key        | CSS variable    | What |
|------------|-----------------|------|
| `measure`  | `--measure`     | Prose column max-width (default `38rem` in juicerblog, juicercafe and juicerchurch; `62ch` in juicerportfolio, juicergallery, juicercook and juicerpodcast; as wide as the page's column in juicerlanding) |
| `gutter`   | `--gutter`      | Outer padding around content blocks |
| `radiusLg` | `--radius-lg`   | Large border-radius (cards, hero panels) |

For `juicerdocs` and `juicerstudy`:

| Key          | CSS variable     | What |
|--------------|------------------|------|
| `contentMax` | `--content-max`  | Prose column max-width (default `48rem`; juicerstudy `38rem`) |
| `sidebarW`   | `--sidebar-w`    | Left sidebar width (default `16rem`) |
| `railW`      | `--rail-w`       | Right TOC rail width (default `18rem`) |
| `radiusLg`   | `--radius-lg`    | Large border-radius |

### Example — quietly retune juicercafe to a teal palette

```toml
[juicercafe]
brand           = "#0f766e"   # teal-700
brandStrong     = "#134e4a"   # teal-900
brandSoft       = "#ccfbf1"   # teal-100
accent          = "#7c3aed"   # violet-600
brandDark       = "#5eead4"   # teal-300 — lifted for dark bg
brandStrongDark = "#99f6e4"   # teal-200
brandSoftDark   = "rgba(94, 234, 212, 0.18)"
accentDark      = "#a78bfa"   # violet-400
fontSerif       = "'Source Serif 4', Georgia, serif"
measure         = "42rem"
```

## Layer 2 — `customCSS`: drop your own stylesheet alongside the theme

For overrides that don't fit a CSS variable (custom selectors, new
animations, third-party widgets), drop a stylesheet under
`static/site.css` (or any name) and list it in `site.toml`:

```toml
customCSS = ["site.css"]
```

The theme's `<head>` partial emits each entry as a `<link
rel="stylesheet">` **after** the bundled theme CSS, so anything in
your file overrides anything in the theme's. The `<style>` block of
Layer 1 comes later still, so a token set in both places has the value
from `[juicerXxx]`. Multiple entries load in the order listed:

```toml
customCSS = ["fonts.css", "branding.css", "site.css"]
```

This is the right layer for:

- Loading a `@font-face` block for a custom font (then point
  `[juicerXxx] fontSerif` at it).
- Adding entire new widgets that the theme doesn't ship.
- Vendor / third-party CSS (Mermaid, KaTeX skin, etc.) that has to
  load on every page.

Files referenced by `customCSS` are still site `static/` content;
they're copied verbatim during build.

## Layer 3 — replace a theme file outright

When a site puts a file in `static/` with the same path as one the
theme ships, the **site copy wins** during the build. So a site can
ship its own `static/juicercafe.css` to fully replace the theme's
stylesheet.

Use this layer sparingly — you lose theme updates for any file you
replace. Layers 1 and 2 cover almost every customisation need; reach
for Layer 3 only when you need to fork.

## Site-wide chrome keys

Top-level `site.toml` keys, distinct from the per-theme `[juicerXxx]`
tables. Every theme reads them, except where the table says otherwise.

| Key                     | Type      | Default | What |
|-------------------------|-----------|---------|------|
| `favicon`               | `String`  | unset   | Path used in `<link rel="icon">`. Browser infers MIME from extension. |
| `hideJuicerCredit`      | `Boolean` | `false` | Set `true` to omit the "Built with juicer" footer line. juicerblog has no such line. |
| `repoURL`               | `String`  | unset   | Git host URL. juicerdocs surfaces a topbar GitHub icon and a homepage "Star on GitHub" button when set; juicerlanding shows the topbar icon, and juicerstudy a homepage button if `repoCTA` in `[juicerstudy]` is `true`; other themes ignore it. |
| `customCSS`             | `[String]`| unset   | List of stylesheet paths to load after the bundled theme CSS — see Layer 2 above. |
| `authorsPath`           | `String`  | `/authors/` | URL prefix for the team listing + per-author archives, which juicerblog, juicercafe and juicerchurch have. See [Template data → authorsPath](/reference/template-data/#renaming-the-url-prefix--authorspath). |
