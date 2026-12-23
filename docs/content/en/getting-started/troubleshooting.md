---
title: Troubleshooting
summary: Common things that go wrong with a fresh juicer install — and the one-line fix for each.
weight: 30
---

This page is organized by **symptom**, not by feature. If something isn't working, scan the headings for what you're seeing on screen, then read the cause + fix below.

## Build / install

### `<src>: there is no site directory here` {#not-a-readable-directory-src}

**Cause.** The `-s <src>` path doesn't exist or isn't a directory. Often a typo or running from the wrong cwd.

**Fix.** Use an absolute path or `pwd && ls <src>` to confirm the directory exists from where you're running juicer. Most juicer commands run relative to the cwd, so `juicer build -s docs/demos/juicerblog` only works from the repo root.

### `unknown base configuration '<name>'` {#unknown-base-configuration-name}

**Cause.** The `--config` flag references a baseline that doesn't exist. Valid values are `simple`, `standard` (default), and `norme`.

**Fix.** Drop the flag — `standard` is what 99% of sites want. If you need a different shape, see [Configuration](/reference/config/).

## Layouts

### A page asks for a layout that isn't there

**Cause.** Either the theme doesn't ship a layout with that name, or the `layout:` frontmatter on a page references one that isn't there. Most often it's a typo (`layout: hime` instead of `layout: home`).

**Fix.** Check the theme's `layouts/_default/` directory for the file you're naming. Themes can opt out of certain layouts (juicerblog ships `home.html` and `archive.html`; juicerdocs doesn't). A `layout:` that names a missing layout is an error that says which page asks for it.

### A page renders with the wrong layout

**Cause.** Frontmatter `layout: foo` is being honored when you didn't mean to set it, or vice versa.

**Fix.** Inspect the page's frontmatter — `layout:` is the override; remove it to fall back to the theme default. See [Templates](/concepts/templates/) for the layout-selection rules.

### A `_index.md` renders as a single post instead of a section

**Cause.** The file isn't named `_index.md` (note the underscore) or sits in the wrong directory. Section pages MUST be named exactly `_index.md` and live at the top of their section directory.

**Fix.** Rename `index.md` → `_index.md` and confirm it's in the section root, not nested in a subdirectory.

## Themes

### Theme renders with no styling at all

**Cause.** The theme's CSS file isn't being copied to the output, OR the `<link rel=stylesheet>` references a path that doesn't resolve.

**Fix.** First check that the theme's `static/<theme>.css` was copied — `ls <dst>/<theme>.css`. If it's not there, your `themeDir` / `theme` keys in `site.toml` aren't pointing at the right directory. Run with `-v` and look for the `themes: …` line; it names the themes juicer is actually using.

### `theme add <git-url>` fails with "no theme name could be taken from" {#theme-add-git-url-fails-with-could-not-derive-theme-name}

**Cause.** The git URL doesn't end in something useful (`.git`, `repo-name`). Common with custom git hosts or odd URL forms.

**Fix.** Pass `-n <name>` explicitly: `juicer theme add https://example.com/weird-url -n my-theme`.

### A new theme doesn't show up after `theme add`

**Cause.** You forgot to update `site.toml` — `theme add` only clones the directory; it doesn't change the active theme.

**Fix.** Add `theme = "<name>"` to `site.toml`. Verify with `juicer config -s <src>` — it prints the settings in alphabetical order, the active `theme` among them.

### Site assets (logo, favicon) override theme assets but they don't appear

**Cause.** Site files DO win over theme files, but only when the file lives at the SAME relative path. A site `<src>/static/logo.png` overrides a theme `themes/X/static/logo.png` — but `<src>/img/logo.png` doesn't, because the theme expects `static/`.

**Fix.** Mirror the theme's directory structure exactly. See [Themes](/concepts/themes/) for the overlay rules.

## Blog features

### Code blocks aren't highlighted

**Cause.** juicer has no grammar for the language on your fence. It colours the common ones without any help; Java, HCL and Terraform are not among them.

**Fix.** Put a TextMate grammar in `<src>/grammars/<language>.tmLanguage.json`. See [juicerblog → Configuration](/themes/juicerblog/configuration/#syntax-highlighting).

### Highlighted code has no colors

**Cause.** The grammar loaded successfully but your theme has no CSS for the `.hl-*` classes the highlighter emits.

**Fix.** Themes that ship a palette (juicerblog, juicerdocs, juicerapi, juicerstudy) handle this automatically. For a hand-rolled theme, copy the `.hl-keyword` / `.hl-string` / `.hl-comment` / etc. block from `themes/juicerblog/static/juicerblog.css` and adapt the colors.

### Date archives `/2024/` etc. aren't being emitted

**Cause.** Either `dateArchives = true` isn't set in `site.toml`, OR the theme doesn't ship `_default/date-year.html` and `date-month.html` (the archives of a missing layout are skipped silently), OR no posts have parseable explicit `date:` frontmatter.

**Fix.** Confirm all three:

1. `grep dateArchives <src>/site.toml` returns `dateArchives = true`.
2. The theme has the layouts: `ls <theme>/layouts/_default/date-*.html`.
3. At least one post has `date: 2024-MM-DD` (or similar) in its frontmatter — a page without one is in no archive.

### Tag pages don't include a post that has the tag

**Cause.** Either the post has `static: true` frontmatter (filtered out of all post listings), or the tag's slug doesn't match what you typed in the URL. Tags are slugified (lowercased, ASCII-folded, runs of non-alphanumeric collapsed to `-`).

**Fix.** Visit `/tags/` to see the canonical slug juicer derived. If your post has `static: true`, that's why — see [juicerblog → Configuration](/themes/juicerblog/configuration/#per-page-frontmatter).

### Author archive page is empty even though the author has posts

**Cause.** The frontmatter `author:` (or `authors:`) value doesn't match any `id` in the `[[authors]]` registry. juicer warns about it and falls back to a stub `{id: <typo>}` so templates can still name them, but the post is in no author's archive. An author with no posts at all has no archive page.

**Fix.** Look in the build's output for `no author in the configuration's 'authors' has the id '<typo>'`: it names the file and line. Correct the page, or the `id =` in your `site.toml` `[[authors]]` block.

### Permalinks `[permalinks]` aren't applying

**Cause.** The section name in `[permalinks]` doesn't match the content directory. `[permalinks] posts = ":year/:slug/"` only applies to pages under `content/posts/` — posts at the root of `content/` are unaffected.

**Fix.** Either move posts under `content/posts/` (recommended for blogs) or list the actual section names you have in `[permalinks]`.

### Aliases redirect to the wrong place

**Cause.** The `aliases:` list is on the wrong page. An alias is an **old** address, and it leads to the page whose frontmatter lists it.

**Fix.** Put the old addresses in the frontmatter of the page they should lead to, each counted from the top of the site: `aliases: [/old-name/, /blog/even-older/]`. Check the rendered alias HTML at `<dst>/<alias>/index.html` to see what redirect URL got baked in.

## Serve / live reload

### `juicer serve` says that the port is in use

**Cause.** Another process (often a previous juicer serve you forgot to stop) holds the port.

**Fix.** Pass a different port: `-p 8089`.

### Live-reload doesn't fire when I save a markdown file

**Cause.** The page wasn't opened from the dev server, OR the file you saved is outside what the site is read from.

**Fix.** Open the page through `http://localhost:<port>/`, not as a `file://` URL. In the browser's devtools → Network you should see a long-lived request to `/__juicer/wait`. If a build failed, the open page shows the error.

### Browser shows old content even after a save

**Cause.** A service worker or a proxy holds the page. `serve` itself asks the browser not to cache.

**Fix.** Hard reload (Cmd-Shift-R / Ctrl-Shift-R). If that doesn't fix it, devtools → Application → Service Workers → unregister.

## Templates

### "there is no variable X" at build time {#unknown-variable-x-at-build-time}

**Cause.** A `{{ X }}` reference points at a variable that isn't in scope at that point in rendering — often a field written without its leading dot. A field that isn't there, such as `{{ .page.subtitle }}` on a page without one, is no error: it comes out empty.

**Fix.** Most variables come from one of three sources: `.page.<...>` (per-page frontmatter + computed fields), `.site.<...>` (site config + global indexes), or local `:=` assignments. Check [Template data](/reference/template-data/) for the available shapes. A common gotcha inside `for` loops: `.foo` resolves against the current iterated element, not the outer scope — use `$.foo` to escape back to the root data.

### Markdown body content doesn't render its `{{ for ... }}` loops

**Cause.** **Intentional**, not a bug. Squiggly templates inside a markdown body are treated as literal text. Only files in `layouts/`, `partials/` and `shortcodes/` execute templates.

**Fix.** Move the loop into the page's layout, or into a [shortcode](/concepts/shortcodes/) that the markdown calls.

## When all else fails

Run with `-v` (verbose) to see what the site was read as — its pages, themes and templates:

```bash
juicer build -s <src> -v
```

Warnings and errors name the file and line they are about. Paste the output into a [GitHub issue](https://github.com/sysl-lang/juicer/issues) along with the smallest reproducer that surfaces it.
