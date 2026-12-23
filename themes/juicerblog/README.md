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
  `brand`, `accent`, `leaf` without forking the CSS.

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
│   ├── folder.html       (section — paginated post list)
│   ├── file.html         (single post)
│   ├── tag-list.html     (/tags/index.html)
│   ├── tag-page.html     (per-tag archive)
│   └── 404.html
├── partials/
│   ├── head.html         (<head> + per-site palette overrides)
│   ├── topbar.html
│   ├── footer.html
│   ├── post-meta.html
│   └── pagination.html
└── static/
    └── juicerblog.css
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
the theme defaults at runtime.
