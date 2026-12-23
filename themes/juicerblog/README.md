# juicerblog

A hand-coded blog theme for [juicer](https://juicer.build). Sibling to
[juicerdocs](../juicerdocs/) but tuned for prose: serif body, generous
measure, warm-neutral palette by default.

## Features it exercises

- `.site.posts` — the home page has the five latest, and `/archive/` all of
  them, by year (`.site.pagesByYear`).
- `.section.paginator` — a section's list is divided into pages of
  `paginate` posts.
- `.page.tags` + `/tags/<slug>/` archive pages.
- `.page.dateLong` / `.page.readingTime` rendered into post meta.
- `[juicerblog]` table in `site.toml` lets a consuming site override
  the palette, the fonts and the sizes without forking the CSS.

## Smoke build

A working demo site that exercises this theme end-to-end lives at
`docs/demos/juicerblog/`. From the juicer repo root:

```
juicer build -s docs/demos/juicerblog -d /tmp/blog-out
```

Then point a browser at `/tmp/blog-out/index.html`. To live-preview:

```
juicer serve -s docs/demos/juicerblog
```

The example resolves the theme via `themeDir = "../../../themes"`. Your own
blog has the theme in its `themes/`, where `juicer theme add` puts it.

## Layout
```
juicerblog/
├── layouts/_default/
│   ├── baseof.html       (HTML envelope)
│   ├── home.html         (home page, with `layout: home`)
│   ├── archive.html      (every post by year, with `layout: archive`)
│   ├── folder.html       (section — paginated post list)
│   ├── file.html         (single post)
│   ├── tag-list.html     (/tags/index.html)
│   ├── tag-page.html     (per-tag archive)
│   ├── author-list.html  (/authors/index.html)
│   ├── author-page.html  (per-author archive)
│   ├── date-year.html    (/<year>/)
│   ├── date-month.html   (/<year>/<month>/)
│   ├── alias.html        (redirect from an old address)
│   └── 404.html
├── partials/
│   ├── head.html         (<head>)
│   ├── palette.html      (per-site palette overrides, and the dark palette's start)
│   ├── topbar.html
│   ├── theme-toggle.html (the button between light and dark)
│   ├── footer.html
│   ├── post-byline.html
│   ├── post-meta.html
│   ├── series-nav.html
│   ├── seo-jsonld.html
│   └── pagination.html
├── shortcodes/
│   └── image.html
└── static/
    ├── juicerblog.css
    └── juicerblog.js
```

## Per-site palette overrides

Default tokens (cream + amber + indigo) are tuned to be pleasant out of
the box. Override per-site in `site.toml`:

```toml
[juicerblog]
brand  = "#0ea5e9"   # cyan
accent = "#0284c7"   # darker cyan for body links
leaf   = "#10b981"   # emerald
```

The override block emits CSS-variable overrides into `<head>` and beats
the theme defaults at runtime. The other keys are in the
[configuration reference](https://juicer.build/themes/juicerblog/configuration/).
