---
title: Configuration
summary: site.toml keys juicercook reads, recipe frontmatter, the [juicercook] palette table, and the categories strip.
weight: 10
---

juicercook reads its configuration from three places:

- A small set of **top-level site keys** (the same ones every juicer theme uses).
- A namespaced **`[juicercook]` table** for palette and font overrides, a logo, and the home-page category strip.
- **Per-recipe frontmatter** — structured fields that drive both the rendered card and the Recipe JSON-LD.

## Quick example

```toml
title    = "Elder & Ash"
tagline  = "A small home cooking website"
author   = "Hanna Petrescu"
baseURL  = "https://elderandash.example"
theme    = "juicercook"

# Image variants — responsive <picture> markup on every recipe hero
# and card.
[images]
enabled = true
widths  = [480, 960, 1600]
formats = ["webp", "original"]
quality = 78

[[topnav]]
label = "Recipes"
url   = "/"

[[juicercook.categories]]
label = "All"
url   = "/"

[[juicercook.categories]]
label = "Breads"
url   = "/breads/"

[[juicercook.categories]]
label = "Desserts"
url   = "/desserts/"
```

A recipe (`content/breads/sourdough.md`):

```markdown
---
title: Sourdough loaf
date: 2024-03-12
servings: 1 loaf
prepTime: PT30M
cookTime: PT45M
image: /img/sourdough.jpg
imageAlt: Crusty boule with an open crumb
summary: A reliable everyday loaf — 25 % whole wheat, 70 % hydration.
ingredients:
  - 500 g bread flour
  - 350 g water
  - 100 g active starter
  - 10 g sea salt
instructions:
  - Mix flour and water; rest 30 minutes (autolyse).
  - Add starter and salt; mix.
  - Bulk ferment 4–6 hours.
tags: [bread, sourdough]
---

Optional body content goes here.
```

And a root index that opts into the home page's card grid (`content/_index.md`):

```markdown
---
title: Elder & Ash
layout: home
---

Optional intro shown above the category chips.
```

## Top-level keys

| Key                | Type        | Default | Notes |
|--------------------|-------------|---------|-------|
| `title`            | `String`    | `"Untitled"` | Brand text in topbar + footer; `<title>` element. |
| `tagline`          | `String`    | unset   | Italic subtitle in the topbar and on the home page; appended to `<title>` when the page title equals the site title. |
| `description`      | `String`    | unset   | `<meta name="description">` of a page without a summary, and the site's description in the JSON-LD. |
| `author`           | `String`    | `"Unnamed"` | Footer copyright, and author of the Atom feed. The author in a recipe's JSON-LD is the page's own `author`. |
| `baseURL`          | `String`    | `"http://localhost:8080"` | Standard juicer key. |
| `theme`            | `String`    | required | Set to `"juicercook"`. |
| `favicon`          | `String`    | unset   | Path to a favicon. |
| `hideJuicerCredit` | `Boolean`   | `false` | Set `true` to remove the "Built with juicer" line. |
| `topnav`           | `[[topnav]]` | unset  | Topbar nav entries, `{label, url}`. |
| `links`            | `[[links]]` | unset   | Footer link entries, `{label, url}`. |
| `sortBy`           | `String`    | `"weight"` | Order of the recipes on a section's page. Set it to `"date"` for the newest first. The home page and the tag pages are by date whatever it says. |
| `customCSS`        | `[String]`  | unset   | Site stylesheets loaded *after* the theme CSS. |
| `[images]`         | `Table`     | unset   | Image-variants pipeline. Strongly recommended — the hero and recipe-card images use it. |

## Per-recipe frontmatter

| Key            | Type     | What |
|----------------|----------|------|
| `title`        | `String` | Required. |
| `date`         | `String` | Needed for the recipe to be on the home page, which is ordered by it. Also `datePublished` in JSON-LD. |
| `weight`       | `Int`    | Place on a section's page, the lowest first. Recipes without one come after, in the order of `sortBy`. |
| `author`       | `String` | The `id` of an [`[[authors]]`](/reference/frontmatter/#authors) entry in `site.toml`. The author in the JSON-LD and `<meta name="author">`; not shown on the page. |
| `servings`     | `String` | "1 loaf", "4–6", etc. Maps to `recipeYield`. |
| `prepTime`     | `String` | **ISO 8601 duration** — `PT30M`, `PT2H`, `P1D`. Readers see "30 min", "2 h", "24 h". Anything else, such as `half an hour`, is shown as you write it, and is not in the JSON-LD. |
| `cookTime`     | `String` | The same. |
| `totalTime`    | `String` | The same. Optional. The recipe's card shows it in place of `cookTime`. |
| `image`        | `String` | Hero photo path. |
| `imageAlt`     | `String` | Alt text. Falls back to the title. |
| `summary`      | `String` | Card summary, line under the title, `<meta name="description">`, JSON-LD description. Without it there is no line under the title, and the others are taken from the start of the page's text. |
| `category`     | `String` | `recipeCategory` — `Dessert`, `Main`, `Side`, etc. |
| `cuisine`      | `String` | `recipeCuisine` — `Italian`, `Indian`, etc. |
| `ingredients`  | `List`   | One string per ingredient line. The Recipe JSON-LD is written only for a page that has it. |
| `instructions` | `List`   | One string per numbered step. |
| `photos`       | `List`   | Optional process photos. Each entry is a string (path) or `{src, alt, caption}` map. Renders below the recipe card. |
| `tags`         | `List`   | Drives `/tags/<slug>/` archives. |

## `[juicercook]` palette overrides

```toml
[juicercook]
brand        = "#7a2e10"   # terracotta
brandStrong  = "#4a1908"
accent       = "#c0571d"   # paprika
brandDark    = "#ffb085"
accentDark   = "#f5915a"
fontSans     = "'Inter', system-ui, sans-serif"
fontSerif    = "'Playfair Display', Georgia, serif"

# Home-page category chips
[[juicercook.categories]]
label = "All"
url   = "/"

[[juicercook.categories]]
label = "Breads"
url   = "/breads/"
```

| Key           | Default                  | What |
|---------------|--------------------------|------|
| `brand`       | `#7a2e10`                | Headings and the site's name. |
| `brandStrong` | `#4a1908`; dark `#ffd2b0` | Links under the pointer. |
| `accent`      | `#c0571d`                | Links, step numbers, borders under the pointer. |
| `brandDark`   | `#ffb085`                | `brand` in dark mode. |
| `accentDark`  | `#f5915a`                | `accent` in dark mode. |
| `fontSans`    | system sans-serif stack  | Body and interface. |
| `fontSerif`   | `'Playfair Display', 'Iowan Old Style', Georgia, serif` | Headings, the site's name, summaries. |
| `fontMono`    | system monospace stack   | Servings and times, step numbers, tags. |
| `logo`        | unset                    | Path of a picture shown before the site's name in the topbar. |
| `categories`  | unset                    | `{label, url}` entries, the chips above the home page's recipes. |

In light mode `brand`, `brandStrong` and `accent` are [a deeper shade where they are the colour of words](/reference/theming/#words-in-the-light-colours) or the ground under them, if the colour itself is too pale to read. The theme's own `accent` is one of these.

Where you set a light colour and not its `Dark` one, dark mode has a [lighter shade of yours](/reference/theming/#dark-mode-from-the-light-colours). The key for `brandStrong` is `brandStrongDark`.

Nothing in the theme has the colour of `brandSoft`, or of `leaf`. `brandSoft` sets `--brand-soft` (`#f4d9c4`; dark `rgba(255, 176, 133, 0.16)`) for a stylesheet of your own.
