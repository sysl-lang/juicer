# The juicer port: plan

juicer is a static site generator: Markdown content, TOML configuration and squiggly templates in, a
finished site out. This is the plan for the sysl version, which replaces the Scala one. The Scala
source is the feature reference, not a specification to copy line by line.

Fixed points:

- juicer is written in sysl and lives in `sysl-lang/juicer`.
- Heading ids are GitHub's slugs.
- Alerts use GitHub's markup (`markdown-alert`), and the themes' CSS is adjusted so the look is unchanged.
- File watching uses libuv's `uv_fs_event`.
- After cut-over the Scala juicer is retired and the Homebrew formula moves to this one.

## 1. Feature inventory

Scala paths are relative to `core/shared/src/main/scala/io/github/edadma/juicer/`. "New" is code
this repository writes. Versions are the packages' latest tags.

| Feature | Scala source | In sysl |
|---|---|---|
| Command line: `build`, `serve`, `config`, `theme add`, `theme upgrade` | `cli/…/Main.scala`, `Command.scala`, `App.scala` | `sysl.args`, new dispatch |
| Config: a baseline (`simple`, `standard`, `norme`) overlaid by every top-level `*.toml` in name order | `BaseConfigs.scala`, `App.scala`, `ConfigWrapper.scala` | toml 0.1.6, new typed config |
| Source walk into a manifest: content, data, layouts, partials, shortcodes, static, bundle assets | `Process.scala` | `sysl.fs.walk`, `sysl.path`, new |
| Theme chain through `inherits`, site files winning | `Process.scala` (`resolveThemeChain`) | new |
| YAML front matter and data files; drafts | `Process.scala`, `package.scala` | yaml 0.2.0, toml 0.3.0 |
| Markdown | `package.scala` (`buildMarkdownConfig`) | markdown 0.5.6, except attributes (gap 4) |
| Emoji shortcodes | markdown's `EmojiConfig` | markdown 0.5.6 `emoji()` |
| Heading shift, unique ids, table of contents, link rewriting | `BuildSupport.scala`, `package.scala` | markdown's `Doc` (`walk`, `set_kind`), `heading_ids()`, new |
| Highlighting from site and theme grammars, with language aliases | `package.scala` (`loadHighlighters`) | highlighter 0.4.0, a few aliases of juicer's own |
| Templates, layouts, partials | squiggly | squiggly 0.3.1 |
| Host functions: `relURL`, `absURL`, `relLangURL`, `absLangURL`, `markdownify`, `imageDims`, `imageVariants`, `srcset`, `asset`, `ogTags`, `i18n` | `BuildSupport.scala` | new, through `Engine.define` |
| Shortcodes: the immediate `[= =]` pass and the deferred `[~ ~]` pass | `Preprocessor.scala`, `ShortcodeParser.scala` | new |
| Permalinks, section graph, cascade, ordering, previous/next, breadcrumbs | `SiteBuild.scala` | new |
| Page-relative links, sub-path rebasing, backlinks | `SiteBuild.scala`, `package.scala` | new |
| Languages, translations, string tables | `SiteBuild.scala` | new; the strings are data files |
| Dates: ISO parsing, long, short and ISO forms, future posts | `SiteBuild.scala`, `package.scala` | `sysl.time`, squiggly `format` |
| Word count, reading time, summary | `SiteBuild.scala` | new |
| Tags, categories, authors, series, date archives, pagination | `SiteBuild.scala`, `paginate.scala` | new |
| Events, calendar grid, photos | `SiteBuild.scala` | `sysl.time`, new |
| Aliases, sitemap, robots, Atom feeds, `search.json`, `404.html` | `SiteBuild.scala` | new |
| Sass, esbuild and copied assets, fingerprinting | `AssetPipeline.scala`, `AssetBuilderBackend.scala` | `sysl.process.capture`, new |
| Image dimensions from headers | `ImageDimensions.scala` | `probe` in stb 0.2.3 and libwebp 0.1.4 |
| Image variants, cached by content hash | `ImageVariants.scala`, `ImageVariantGenerator.scala` | stb 0.2.3 (decode, resize, JPEG, PNG), libwebp 0.1.4, libavif 0.2.1, lcms2 0.1.0 (colours) |
| Development server | `serve.scala` | GAP 1: httpd is not a library |
| Live reload: watch, debounce, rebuild, long-poll | `serve.scala` | kairos 0.1.21 `uv.watch`; Linux is gap 2 |
| `theme add`, `theme upgrade` through `git` | `ThemeCommands.scala` | `sysl.process`, `sysl.fs.copy_dir_all`, new |

The installed Scala binary cannot run `sass`, `esbuild`, `magick` or `git`, because those calls work
only on its JVM build. The sysl juicer has one build, and it can.

### What was checked by running it

On macOS arm64 with sysl 0.22.0:

- One program that depends on markdown, highlighter, squiggly, toml, yaml, stb, libwebp, kairos,
  llhttp and libuv builds and runs (with json held at 0.2.6, which squiggly 0.1.5 needed; see gap 5).
- Running `git` and collecting its output works. So do decoding a PNG, resizing it and encoding WebP,
  parsing a date, and formatting a date in a template.
- A recursive watch reports a file written in a subdirectory.
- Over the juicer, sysl, texish and fettle docs trees, all 55 grammars load without a warning and all
  434 templates parse. 439 of 442 front matters parse. The three that do not are in section 3.

Running `sass` and `esbuild` themselves, and everything on Linux, has not been tried.

## 2. Gaps

Each is fixed in the repository named, not worked around here.

| # | Gap | Evidence | Repository | Blocks |
|---|---|---|---|---|
| 1 | httpd cannot be imported, and its routes are fixed | A program that names it as a dependency fails: `'httpd' has no modules — a package is a tree of directories holding source, each of them a module, and there is nothing here to import`. `serve` takes an address and a `Config`, with no request handler | httpd | nothing once httpd 0.2.0 is released, which juicer uses |
| 2 | A recursive watch is not recursive on Linux | Documented in libuv's README: `FS_EVENT_RECURSIVE` "is not honoured there and each subdirectory needs a watcher of its own". Not run on Linux. `sysl.fs.watch` is non-recursive by design | libuv | nothing: fixed by `watch_tree` in libuv 0.1.25, which juicer uses |
| 3 | No AVIF | stb's `decode` answers `unknown image type` for an AVIF file, libwebp handles WebP only, and there is no AVIF package | a new binding | nothing: fixed by the package libavif 0.1.0, which juicer uses |
| 4 | No attribute syntax in markdown | `## Hello {#own .big}` renders as `<h2 id="hello-own-big">Hello {#own .big}</h2>`, and `{width=30}` after an image stays as text | markdown | nothing (decision 1) |
| 5 | squiggly 0.1.5 does not build with json 0.5.0 | `enum 'Json' has no variant 'Real'` at `convert.sysl:53`. It builds with json 0.2.6 | squiggly | nothing: fixed in squiggly 0.2.0, which juicer uses |
| 6 | No Linux x86-64 build of sysl | The 0.23.0 release has `darwin-arm64` and `linux-arm64` archives only, and the docs workflows run on `ubuntu-latest`, which is x86-64 | sysl | cut-over in CI |
| 7 | Code spans after an unmatched run of backticks are lost | ``` A `` b `c` d `e` f ``` leaves `` `e` `` as text; the spec makes it code. `closing_ticks` in `inlines.sysl` goes on recording runs once a search has reached the end, so an earlier run replaces the last one | markdown | nothing: fixed in markdown 0.5.6, which juicer uses |
| 8 | A quotation mark after `(` or `[` can close instead of open | `("+0")` prints `(”+0”)`, and cmark 0.31.2 `--smart` prints `(“+0”)`. The `open` test in `smart_punctuation.sysl` lacks cmark's exception for a quote after `(` or `[` | markdown | nothing: fixed in markdown 0.5.6, which juicer uses |
| 9 | A parsed TOML or YAML value did not say where it was | `title = 3` parsed to `Entry(key: "title", value: Int(3))`, with no position, so a value of the wrong type was reported without a line | toml, yaml | nothing: fixed by `parse_located` in toml 0.2.0 and yaml 0.2.0, which juicer uses |
| 10 | YAML numbers lost the text they were written as | `version: 1.10` read as `1.1` and the key `007` as `7`. The Scala juicer keeps `1.10` | yaml | nothing in yaml: fixed in 0.2.0. Keys and values keep their text in juicer (gap 13) |
| 11 | A key given twice in a YAML mapping was accepted | `a: 1`, `a: 2` parsed to a map with both entries; YAML 1.2 requires keys to be unique | yaml | nothing: yaml 0.2.0 refuses it, naming both lines |
| 12 | One grammar cannot include another | With highlighter 0.3.1, `{"scopeName":"text.html","patterns":[{"include":"source.css"}]}` left its CSS uncoloured, with no warning | highlighter | nothing: fixed in highlighter 0.4.0, which juicer uses |
| 13 | A template's number cannot keep the text it was written as | `Value` has `Int(n: long)` and `Real(x: real)` only, so `version: 1.10` prints as `1.1`, `code: 007` as `7`, and `9223372036854775808` without its last digits. Holding the text as a `Str` would print it, and stop it comparing and calculating as a number | squiggly | nothing: fixed in squiggly 0.3.0, which juicer uses |
| 14 | A TOML number loses the text it was written as | `version = 1.10` is `Float(x: 1.1)`; `Value` has no text beside it, as yaml 0.2.0's has | toml | nothing: fixed by `Node.text` in toml 0.3.0, which juicer uses |
| 15 | An image that is not sRGB cannot be converted to it | stb and libwebp give the samples as they are and drop the ICC profile, so a copy of a Display P3 photo would show paler colours. juicer reads the profile's name from the header, makes no copies and says `the image's colours are Display P3, and copies would lose them, so it is used as it is` | a new package for colours | nothing: fixed by the package lcms2 0.1.0, with which juicer converts such images to sRGB (97) |
| 16 | The inks of a CMYK JPEG cannot be read | stb's `decode` has `Channels` for one to four channels of grey and RGB, and stb_image multiplies the inks into RGB before it answers (`stbi__blinn_8x8` in `load_jpeg_image`), so a CMYK profile has nothing to be applied to. Without Adobe's mark it reads the inks as YCbCr, which gives wrong colours and no error | stb, or a binding of libjpeg-turbo | copies of CMYK JPEGs with a profile, which are used as they are with a warning (103) |

What httpd owes: an importable module; a handler that receives the request (method, path, query) and
answers a status, headers and body; a handler that may wait, for the long-poll; and an "address in
use" error the caller can tell apart, so `serve` can name the port and `--port`.

Areas looked at and found not to be gaps:

- **Time zones.** juicer computes everything in UTC, and `sysl.time` covers that.
- **Localized dates.** Month and weekday names are English in `sysl.time` and squiggly. They are
  English in the Scala juicer's own dates too, so nothing is lost.
- **Runaway grammars.** The Scala juicer stops a highlighter after five seconds. Oniguruma's binding
  has a retry limit instead, so no thread is needed.
- **Built-in files.** sysl's `embed_dir` reads a directory at compile time.

## 3. Markdown differences

On the maintainer's docs, sysl's markdown is right almost everywhere it differs from the Scala juicer.
Two kinds of difference are bugs in it (gaps 7 and 8), two are cmark's own quote rules printing the
wrong quote, and three are markup or class names that a theme may see.

### Method

The Scala side is the installed juicer 0.4.8 building each site's `content/` with a layout that prints
only `{{ .content }}`, GitHub slugs, no heading shift and no grammars. The sysl side is markdown 0.5.4
with footnotes, tables, strikethrough, autolinks, task lists, emoji, math, alerts, smart punctuation,
definition lists and heading ids.

Both outputs are read as HTML and compared tag by tag, attribute by attribute and word by word. Only
these are ignored: the order of attributes, `<br />` against `<br>`, how a character is escaped,
whitespace beside a block tag, and which whitespace separates two words. Inside `<pre>` every
character counts. A *place* is one run of tokens that differs.

- **The comparison can fail.** Eleven alterations to a rendered page were each reported: a letter, a
  heading id, a link, code indentation, a blank line ending a code block, a missing space between words
  or before a code span, a character escaped twice, a missing `<p>`, a language class, a `<td>` made `<th>`.
- **Every page was also compared with cmark-gfm 0.29.0.gfm.13**, with `--smart`. On 285 of the 286 pages
  without shortcodes, sysl's output is the same, heading ids aside. The other page is the math row below.
- **Each kind was reduced to a minimal input**, run through both juicer 0.4.8 and sysl's markdown.

Highlighted code is not compared: no grammars were loaded.

| Docs | Pages | Compared | The same | Different | Places |
|---|---|---|---|---|---|
| texish (the Scala version's docs; the rewrite has no docs site) | 38 | 38 | 22 | 16 | 99 |
| juicer | 87 | 56 | 51 | 5 | 19 |
| fettle | 16 | 16 | 8 | 8 | 40 |
| sysl | 179 | 179 | 71 | 108 | 596 |

The 31 juicer pages not compared are the ones that call shortcodes; see below.

### Every difference

The columns count places. "cmark" is 0.31.2.

| # | Difference | Input | Scala | sysl | texish | juicer | fettle | sysl docs | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `'` straight after a code span, link or emphasis | `` `box`'s `` | `‘s` | `’s` | 11 | 1 | 33 | 550 | sysl is right, as cmark |
| 2 | `"` closing after a code span or an HTML tag | `` "on `T`" x `` | `“` | `”` | 1 | 1 | 0 | 4 | sysl is right, as cmark |
| 3 | `"` opening after a slash | `"a"/"b"` | `“a”/”b”` | `“a”/“b”` | 0 | 1 | 0 | 0 | sysl is right, as cmark |
| 4 | An escaped pipe in a code span in a table cell | `` `x\\|y` `` | `x\\|y` | `x\|y` | 58 | 0 | 3 | 21 | sysl is right, as cmark-gfm |
| 5 | A tab inside a code block | a fenced line starting with a tab | four spaces | the tab | 0 | 0 | 0 | 8 | sysl is right, as cmark. A theme that wants four columns sets `tab-size: 4` |
| 6 | A heading on the line after a list item | `- item`, then `## Heading` | the heading is inside the `<li>` | the list ends first | 0 | 0 | 0 | 2 | sysl is right, as cmark |
| 7 | Code spans after an unmatched run of backticks | ``` A `` b `c` d `e` f ``` | `c` and `e` are code | `c` is code, `e` is text | 28 | 0 | 4 | 0 | **sysl is wrong** (gap 7) |
| 8 | `"` after `(` or `[`, before punctuation | `("+0")` | `“+0”` | `”+0”` | 1 | 0 | 0 | 1 | **sysl is wrong** (gap 8); cmark prints `“+0”` |
| 9 | `'s` after a symbol, with another `'` later in the paragraph | `C#'s x and Go's y` | `C#’s` | `C#‘s` | 0 | 0 | 0 | 4 | source; cmark prints the same as sysl |
| 10 | Quotation marks at the start of emphasis, before punctuation | `*"'N' stands for"*` | `“’N’` | `”‘N’` | 0 | 0 | 0 | 5 | source; cmark prints the same as sysl, and Scala's is wrong too |
| 11 | Inline math | `$x$` | `class="math inline"` | `class="math math-inline"` | 0 | 0 | 0 | 1 | port, and source |
| 12 | Alerts | `> [!NOTE]` | `callout callout-note`, with inner `div`s | `markdown-alert markdown-alert-note`, with `<p class="markdown-alert-title">` | 0 | 10 | 0 | 0 | port: the CSS of juicerdocs, juicerapi and juicerstudy |
| 13 | Footnotes | `x[^a]` | classes and ids only | the same, plus `data-footnote-*` and an `aria-label` | 0 | 6 | 0 | 0 | sysl is right, as cmark-gfm. CSS by class still applies |

What the rows that need work ask for:

- **7.** The CommonMark spec makes `` `e` `` a code span, and commonmark.js and markdown-it both do.
  cmark and cmark-gfm have the same bug as sysl, so comparing against them does not show it. Apart from
  the bug, two sources do not say what they mean, in either juicer: the texish pages that write
  ```` `` `` `` ```` to show two backticks, and fettle's `reference/language.md`, where a single-backtick span
  holds `` `(string, int)` ``. Each needs a longer fence.
- **8.** The markdown package says its quote rules are those of cmark's `--smart`, so cmark 0.31.2 decides
  this one. cmark-gfm 0.29.0.gfm.13 is older and prints what sysl prints.
- **9 and 10.** Write the curly quote itself in those nine places in the sysl docs. Row 9 is in
  `getting-started/performance`, `library/complex`, `reference/statements` and `reference/traits`; row 10
  is in `reference/generics`, `reference/modules` and `reference/lexical`.
- **11.** `api/sysl-term` holds a line of sysl, `println(f"${…}…${…}")`, outside a code block, and both
  versions read it as math. The doc comment in sysl's `sysl.term` needs a code block there. Where
  math is meant, both versions write the same `\(…\)` for KaTeX to find; CSS written for `.math.inline`
  must name `.math-inline`.

### Link destinations

juicer rewrites a relative destination to the page's URL after parsing, so the raw destinations cannot
be read from its output. The comparison applies juicer's own resolving rules to sysl's destinations
and compares the results. **All 4,520 destinations agree**: 83 in texish, 161 in juicer, 155 in fettle
and 4,121 in sysl. Of them 119 are relative and were resolved; the rest are absolute, site-rooted or
fragments, and are compared as written.

The port keeps those rules: a relative link is resolved against the source file's directory, not the
page's URL. Seventeen relative links are written for the other reading, and lead to no page in either
version. They are for the sources to fix, and they fail S7's link check until then:

| Docs | Links | Example |
|---|---|---|
| texish | 5, in `guide/hyphenation` and `reference/commands` | `../cjk/` in `guide/hyphenation.md` gives `/cjk` |
| juicer | 9, between a theme's `demo` and `configuration` pages | `../configuration/` in `themes/juicerblog/demo.md` gives `/en/themes/configuration` |
| sysl | 3, in `reference/declarations` and `reference/modules` | `../patterns/` in `reference/declarations.md` gives `/patterns` |

Checking every link of the juicer and sysl docs, built with plain layouts, found 13 more that lead to
no page, which that comparison did not cover:

| Docs | Links | Which |
|---|---|---|
| juicer | 7 relative, on pages with shortcodes | `../template-data/` (5) and `../template-syntax/` in `reference/config.md`, `../config/` in `reference/template-data.md` |
| juicer | 5 from the top of the site | `/reference/image-variants/` (3), `/reference/search/`, `/juicerdocs/` |
| sysl | 1 from the top of the site | `/reference/functions/` in `library/args.md` |

It also found links to anchors that are not there, 12 in juicer and 223 in sysl. Those looked at are
written for the Scala juicer's slugs, and move with decision 6.

### Pages with shortcodes

Of the 34 juicer pages that contain `[=`, three only show the syntax, escaped as `\[=`. They were
compared with the backslash removed. The other **31 call shortcodes and are skipped**: juicer
expands a shortcode before Markdown is parsed, and the result is Markdown or HTML that the parser then
reads. Without that pass sysl's side holds the call itself, so a comparison would show only that.

To render them the port needs:

- the pass over the source before parsing, which also reaches into code blocks, and `\[=` for a literal `[=`;
- shortcodes with a body, nested ones included, and `markdownify` inside their templates;
- the 14 shortcodes these pages call: `badge`, `button`, `buttons`, `collapse`, `danger`, `filetree`,
  `github`, `kbd`, `note`, `steps`, `tab`, `tabs`, `tip` and `warning`.

The second pass, `[~ ~]`, which runs after the site is assembled, is described in these docs but never
called, so its tests are the only check on it. The 31 pages are compared in S7.

### Differences these docs do not show

The first three were reproduced with minimal inputs. The front matter row comes from parsing the four docs trees.

| Difference | Scala | sysl | Effect |
|---|---|---|---|
| The default slug of `Hello, World & More_stuff: A/B` | `hello-world-more-stuff-a-b` | `hello-world--more_stuff-ab`, as GitHub | anchors move on pages not already using `slugStyle = "github"` |
| A definition whose text continues on the next line | the second line falls out of the list | it stays in the definition | sysl is right; the port tests that `definition_lists()` is on |
| A definition of one line | its text is wrapped in `<p>` | no `<p>` | CSS that relies on `dd p` |
| A front matter value that starts with a backtick | read | libyaml refuses it, as YAML reserves the character | quote `summary:` in three sysl reference pages: `ffi`, `attributes` and `vectors` |
| Attributes, `{#id .class}` | read | `{#id}` alone, at the end of a heading, is read (148); the rest is left as text (gap 4) | none in the five sites that use juicer today: fettle's 293 are all an id on a heading |

## 4. Layout and data

```
sysl.hocon
main.sysl                 calls `run` and exits with its answer
sh/sysl/juicer/
    command.sysl          the command line and what each command does
    config.sysl           overlay, typed access, `config`'s output
    baselines/*.toml      the base configurations, embedded
    error.sysl            `BuildError`
    source.sysl           the walk, theme chain, layers of themes and site
    data.sysl             front matter and data files
    markup.sysl           markdown options, headings, contents, links, highlighting
    shortcode.sysl        both shortcode passes
    host.sysl             the functions templates call
    graph.sysl            cascade, permalinks, sections, links between pages
    languages.sysl        languages: their settings, places, translations, and `.site` in each
    bundles.sysl          the files beside pages
    collect.sysl          taxonomies, authors, series, archives, events, photos
    render.sysl           pages: parsed, placed, finished and laid out; later archives
    publish.sysl          the finished site put in its destination
    outputs.sysl          feeds, sitemap, robots, search, aliases, 404
    assets.sysl           Sass, esbuild, fingerprints
    images.sysl           dimensions and variants
    image_header.sysl     size, orientation, animation and colours from an image's header
    image_colours.sysl    the way from an image's colours to sRGB
    serve.sysl            server, watcher, live reload
    themes.sysl           theme add and upgrade
themes/                   the official themes, decision 5
docs/                     juicer's own site, and the themes' demos in `demos/`
tools/compare.py          builds a site with both versions and compares them, for the change-over
tools/markup-site/        a site with every kind of markup that a theme styles
```

| Type | Holds |
|---|---|
| `Config` | the settings that place and name things, typed; the source root, absolute |
| `Settings` | every key with the file that set it, asked by type: `text`, `truth`, `number`, `names` |
| `Site` | the manifest: pages, bundle assets, templates by kind, static files, data, the theme chain, warnings |
| `Page` | path, cleaned section and name, front matter with what its sections pass down, Markdown body and the line it begins on |
| `ParsedPage`, `Placed`, `Described` | a page with its date and `Doc`; then with its address, file and weight; then with its contents, summary and template records |
| `Section` | a directory of the content: its index page if it has one, its pages, the directories in it, and `.section` |
| `Collections` | taxonomies, authors, posts, years, events, the calendar and photos: what they put in `.site`, and the pages they have |
| `Graph` | the tree of sections and the reading order |
| `Sites` | `.site` as the pages of each language see it, and the whole of it |
| `Bundles` | the published files that stand beside pages, with their addresses |
| `SiteLink` | a link from a page to somewhere in the site: its line, what was written, and the address it leads to |
| `BuildError` | a message and, where known, a file, line and column |

`Site` says what there is and writes nothing: static files and assets are lists, and the stage that
renders copies them. A later stage reads its own keys through `config.settings`, so a value of the
wrong type is reported against the file that set it. Front matter and data files are held as
squiggly's `Value`, the one form that both TOML and YAML convert into.

The walk tells directories apart by device and inode, so no spelling of a path (relative, through a
link, or in another case) lets an excluded directory in.

The rest of the template data is built from these types at the edge. The build is a sequence of
functions, each taking the previous one's result, so the order is in the types and not in the order
of declarations. Two orderings matter: a page is parsed before the section graph exists, and its
links are resolved and its HTML written after, because a relative link needs every page's URL.

## 5. Stages

Line counts are estimates, taken from the size of the Scala code and specs. Each stage lands on its
own with its tests; specs keep their Scala names below.

| Stage | Contents | Specs ported | Code | Tests | Needs |
|---|---|---|---|---|---|
| S0 | Package work in other repositories: httpd (gap 1), libuv (2), squiggly (5), sysl (6) | theirs | – | – | – |
| S1 | Command line, config, source walk, theme chain, front matter, data | ExcludeDirs, RelativeSourcePath, DataFiles, ThemeInheritance, BuildVersion | 800 | 500 | – |
| S2 | Markdown, highlighting, shortcodes, layouts and partials. First working `build` | HeadingShift, DuplicateHeadingId, Slug, SlugStyle, PageSlugStyle, Highlighter, DeferredShortcode, LayoutOverride, NestedPartial, CommentsSlot, GlobalRootScope, WordCountReadingTime, JuicerBuild (part) | 1,000 | 1,200 | S1 |
| S3 | Section graph, cascade, permalinks, links, bundles, languages, dates | Sections, Cascade, Permalinks, RelativeLinks, SubpathLinks, Backlinks, Bundles, I18n, Dates, FuturePosts, Sitedata, JuicerBuild (rest) | 1,100 | 1,700 | S2 |
| S4 | Collections, archives, pagination, events, photos, and all generated files | Taxonomies, Authors, Series, Pagination, DateArchives, Aliases, Feeds, Robots, SearchJson, OgTags | 1,000 | 1,100 | S3 |
| S5 | Asset pipeline and images | AssetPipeline, ImageDimensions, ImageDimsBuiltin, ImageVariants, ImageVariantGenerator, ImageVariantsBuiltin | 600 | 700 | S2 |
| S6 | `serve` and live reload | LiveReload, plus tests over real sockets | 350 | 250 | S2, gap 1 |
| S7 | Themes copied and restyled; cut-over | the checks below | 100 | 100 | S4–S6, gap 6 |
| S8 | The theme system | ThemeAdd, plus new tests | 500 | 400 | S1; independent of S2–S7 |

That is about 5,000 lines of code and 5,600 of tests before S8. S4, S5 and S6 can run in parallel
with one another once their own dependencies have landed.

New tests that no Scala spec covers: a definition whose text continues on the next line, a table
cell with `\|` in code, a malformed front matter naming its file and line, and one test per Markdown
extension that juicer turns it on.

### S7: the cut-over check

Themes are copied from the Scala repository at `464dbd7` or later, where juicerdocs has folding sidebar
sections, `nav` and `editURL` in `site.toml`, section card icons, heading permalinks, a print stylesheet
and its script's words in the language files. `JuicerdocsThemeSpec` lists the markup those templates
write and is ported with them. The alert CSS is then changed, with before and after
screenshots of the same pages in light and dark.

Build the sysl, texish and fettle docs with the released Scala juicer and with this one, from the
same sources, and compare the two output trees:

1. The same set of files, by path.
2. HTML compared after the normalization in section 3, **with link destinations included**.
3. `sitemap.xml`, `robots.txt`, `search.json` and feeds compared as data, ignoring build times.
4. Every internal link and anchor in the new tree resolves.

`tools/compare.py` does all of this for one site, and compares screenshots too; its head says how.

Every difference is either fixed or listed with its reason; "it looks the same" is not a reason. The
sysl docs also exercise Sass and a three-deep theme chain, so the Scala side is run on the JVM there.
The texish docs are the Scala version's until the rewrite has its own.

Then the Homebrew formula moves. It depends on libuv, libyaml, webp and oniguruma, which juicer links;
`sass`, `esbuild` and `git` stay optional tools found on `PATH`. The workflows that run the Scala
juicer change with it: juicer's own docs, sysl, sysl.sh, texish and fettle.

### S8: the theme system

- `juicercommon` built into the binary, so any theme can inherit it without installing it.
- `theme add` and `theme upgrade` in the native binary, which today work only on the JVM.
- `theme add` also fetching the parents a theme inherits, from sources named in its `theme.toml`.
- A `requires` version in `theme.toml`, checked before the build starts.
- The official themes kept in this repository.

Plain `theme add` and `theme upgrade`, about 200 lines and 100 of tests, land before cut-over.

## 6. Decisions

Made on the maintainer's behalf on 2026-12-22 and open to review; any of them can be reversed.

| # | Decision | Why | Rejected |
|---|---|---|---|
| 1 | `{#id .class key=value}` attributes are dropped | GitHub does not read them and the docs do not use them | An extension in markdown, which can still be added if a site needs it |
| 2 | The `avif` image format is kept, on a new libavif binding | A format the Scala juicer has should not be lost at cut-over | Refusing it with a message |
| 3 | sysl publishes a Linux x86-64 archive, and juicer a binary built with it | Every docs workflow runs on x86-64 | Moving the workflows to Arm runners, which is the fallback |
| 4 | A user's mistake prints `juicer: <file>:<line>: <message>` and exits 1 | A stack trace tells a site's author nothing | – |
| 5 | The theme system (S8) is accepted. Plain `theme add` and `theme upgrade` land before cut-over, the rest after it | Themes can then be installed without copying their parents by hand | Holding cut-over for all of S8 |
| 6 | `slugStyle = "juicer"` is dropped, with a warning that anchors follow GitHub | One slug rule, the one readers know | Keeping both |
| 7 | A command-line mistake also exits 1 | One rule for every mistake a user makes | 2, which `sysl.args` uses |
| 8 | A theme the site names that is not installed is a warning | The Scala juicer drops it in silence, and a misspelt name then shows only as a missing template | An error, which would stop sites that build today |
| 9 | Two data files of one site for the same place in `.site.data` are an error | The Scala juicer keeps whichever it read last | – |
| 10 | A name that is only a number keeps it: `404.md` is `404` | The Scala juicer strips it as an ordering prefix and leaves `-` | – |
| 11 | `.git` is never read | With the `simple` baseline it would be copied into the site | – |
| 12 | `config` writes values as TOML | They can be pasted back into a site's configuration | The Scala juicer's `{key: value}` |
| 13 | A theme is fetched beside the installed one and swapped in; one with a symlink leading outside it is refused | A failed fetch leaves the old theme alone, and a build cannot publish files from outside the site | The Scala juicer deletes first and copies links |
| 14 | `theme add --force` refuses the site's own directories, and `theme upgrade <name>` fails for a theme with no record | Neither should pass in silence | – |
| 15 | Deferred shortcodes are read before Markdown and filled in after it. One written by another shortcode's template is not expanded | Markdown changes the quotes in their arguments, and their line would be lost. No bundled theme writes one | Finding them in the HTML, as the Scala juicer does |
| 16 | A `layout:` that names a missing layout is an error | The Scala juicer renders `baseof` alone, which looks like an empty page | – |
| 17 | `relURL` and its kin leave `mailto:`, `tel:` and `//host` addresses alone | The Scala juicer prefixes them, which breaks them | – |
| 18 | Code is coloured without any `grammars/` in the site, by the highlighter's grammars and juicer's own for squiggly. All are one set: a site's own win, then its themes', for the language and where another grammar includes it. A grammar holds its scope name whatever its file is called | The Scala juicer colours nothing until a site supplies grammars | A set per grammar, which cannot colour one language inside another |
| 19 | Only permissively licensed grammars are carried, by the highlighter or by juicer, so Java, HCL and Terraform are not. juicer keeps no copy of a grammar the highlighter carries | Theirs are EPL 2.0 and MPL 2.0. A site can add them itself | Carrying every grammar VS Code has |
| 20 | A grammar that does not load is a warning naming its file | The site still builds, with that language plain | An error |
| 21 | A build is written whole into a directory inside the destination, then moved into place a file at a time. A record, `.juicer-files`, names what juicer wrote; of that, what the site no longer has is removed | A failed build leaves the last one alone, and a stale page or a withdrawn draft does not stay published | The Scala juicer writes in place and never removes anything. Replacing the whole directory would delete a `.git`, or what another program adds after the build |
| 22 | A destination that is, or holds, a directory the site is read from is refused | Its files could be overwritten | – |
| 23 | `htmlDir` is `""` unless a site sets it: a page's file is at its address. A site that sets it still has the pages of sections written under it, with addresses that leave it out | With the Scala juicer's default, `"html"`, a site that did not set it had links leading nowhere, and every real site sets it to `""` | Keeping `"html"`; ignoring the setting |
| 24 | Two pages that come out in one place are an error. A page over a static file is a warning | The Scala juicer keeps whichever it wrote last | – |
| 25 | A `date` that is not a date is a warning, and the page is one without a date (169) | The Scala juicer uses the file's in silence | An error |
| 26 | While deferred shortcodes are expanded, every page's summary and word count are what they are without them, and no page has `.content` | What a shortcode sees then does not depend on the order of the pages | – |
| 27 | `.site.toc` links to pages' addresses, and `{ "Words" = "page.md" }` in `nav` uses the words | The Scala juicer links to `/_index` and to addresses without the last slash, and ignores the words | – |
| 28 | A setting is reported at the line its winning value is written on, and a wrong element of a list at the element's own. One given on the command line is reported as `--baseurl: <message>` | The line to change is the one that took effect | The line of the key, or of the list |
| 29 | A setting a page inherits is reported with the page's name and no line | It is not written in that page | Line 1, which would be false |
| 30 | Two keys of a YAML mapping with one name, such as `1` and `"1"`, are an error naming both lines | A template could reach only one of them | Keeping the last in silence |
| 31 | A YAML key that is a list or a mapping is an error | It has no name for a template to use, and it is mostly an unquoted `{{ … }}` | The text it would print as |
| 32 | A number in front matter, a setting or data stays a number, and prints as it was written | Text would print right and then compare and calculate wrong | Holding it as text; guessing which numbers are versions |
| 33 | What an index passes down is merged into a page's front matter before anything reads it, so `draft`, `date`, `layout` and `headingShift` can all be passed down. A `cascade` that is not a map is a warning | One front matter for the whole build | The Scala juicer's rule: drafts, future dates and `headingShift` go by the page's own front matter alone |
| 34 | A draft index still passes down what it has | Its pages are published, and should not change when it is | – |
| 35 | Pages of one weight, or of none, are in order of their names on disk | A leading number, which addresses leave out, then orders them as it orders the files | The Scala juicer's order, by the name in the address |
| 36 | A directory without an index is a section without a page: its pages have previous and next, and the parent and ancestors above it, and the sections in it are listed by the one it is in | – | The Scala juicer leaves such pages without a parent, and out of previous and next |
| 37 | The section is `.section`, as the themes have it, and `.page.section` too | A deferred shortcode sees `.page` and not `.section` | – |
| 38 | The records that `parent`, `ancestors`, `prev`, `next`, `pages` and `subsections` lead to do not have `parent`, `ancestors`, `prev`, `next` or `section` themselves | No circle can be reached from a template, so printing or comparing a page ends, and memory is freed | One record for a page everywhere |
| 39 | An unknown part of a permalink pattern, such as `:yeer`, and a `..` in one are errors | The Scala juicer publishes pages at `/:yeer/` | – |
| 40 | Two pages at one address are an error naming both files, also where `htmlDir` gives them different files | A reader could reach only one | Comparing files alone |
| 41 | Links are checked against everything the build makes, once it is made: a link, or an image, that leads to nothing in the site is a warning. A stage that adds files adds them to `Outputs` before that | One rule for pages, static files and whatever later stages write | Checking relative links to pages alone; an error, which would stop sites that build today |
| 42 | A missing anchor on a page that exists is not reported | An `id` may come from raw HTML, a shortcode or a layout | – |
| 43 | A relative link may also be written as an address, `next/` beside `02-next.md`, and gets the page's address with its last slash | The Scala juicer finds only names on disk, and drops the slash | – |
| 44 | The line of a link that a shortcode wrote, or that is in the body of a `[= =]` call, is the call's | The template decides what becomes of the body, so its lines cannot be followed | – |

<!-- numbers -->
| 45 | A `draft` that is not true or false, an empty one included, is an error at its line, in a page and in a `cascade`, whether or not drafts are asked for | `draft: yes` and `draft: "true"` are text in YAML 1.2, and such a page was published without a word | A warning, which still publishes the page; reading `yes` as true |

<!-- collections -->
| 46 | Terms that come to one address are one term, with the pages of them all, each once. It is named by the spelling most pages use, then by the first in byte order, capitals first. A warning says so where they differ in more than capitals, as `C++` and `C#` do | The name does not depend on the order of the files, and the themes make a term's link with `slugify`, so two addresses would not be reached | The Scala juicer's first spelling met, and a page twice that writes a tag twice; an error |
| 47 | A site defines a taxonomy with `[taxonomies]` and `cuisine = "cuisines"`: the name of one term, for the layouts `cuisine-list` and `cuisine-page`, and of all, for front matter, `.site` and the address. Tags and categories are always there. One that would hide something in `.site` is an error | Layout names need the singular, which cannot be worked out | A list of plurals; replacing the two usual ones |
| 48 | A page that says no date is listed after those that do, by its path, wherever pages are ordered by date | A file's time differs from one copy of a site to another, so the order would too | The Scala juicer's order by the file's time |
| 49 | A term, an author, `.site.posts` and the archives lead to the record in which `series` is the name. `.page.series`, and `series` in `.site.pages`, is the map | It is the record that every other list has, and `juicerchurch` prints `series` from it | The Scala juicer has the map in some lists and the name in others |
| 50 | Tags and authors' pages leave out section indexes, and the archives of years hold what `.site.posts` holds | An index is not a post, and `.site.pagesByYear` and the pages it links to agree | The Scala juicer lists indexes for authors and years, and static pages for years |
| 51 | Only a section's list is divided into pages. Where the layout writes the same for the second as for the first, only the first is kept | A layout that shows nothing of the paginator would give copies that nothing links to | Dividing terms' and authors' pages, whose layouts have no paginator |
| 52 | `paginate = 0` puts all pages on one | The Scala juicer says so in its comments, and puts one on each | – |
| 53 | A page of a collection in the place of a page of the content is an error naming both | The Scala juicer writes over it | – |
| 54 | A setting that is wrong (`sortBy`, `paginate`, `authorsPath`, `calendarMonths`, `[[authors]]`, `[taxonomies]`) is an error at its line. The same in a page is a warning, and the site's is used | As for `weight` | The Scala juicer's silence |
| 55 | Two authors whose ids differ only in capitals are an error, as is an id with a `/`, `\`, `?`, `#` or `%`. A page's author who is not in `[[authors]]`, where there is one, is a warning | An id is a directory's name and is written in addresses as it is | – |
| 56 | `recurring` is `weekly` or `true`; with anything else the calendar has the event's own day, with a warning | The Scala juicer shows a `monthly` event every week | – |
| 57 | A term without a letter or digit of any script, such as `!!`, is left out, with a warning | `slugify` gives it no address, and the themes link with `slugify` | An address of its own that no theme would link to |
| 58 | Each language has collections of its own pages at its own addresses, `/fr/tags/vin/`, and may set `authors`, `authorsPath`, `paginate`, `sortBy`, `calendarMonths` and `dateArchives` for itself. `taxonomies` is for the whole site | A term's page would otherwise mix languages. The keys of front matter are one for the site, and pages could not be matched if they differed | – |
| 59 | A page in no language is in the default language's collections, and those are what the whole of the site shows | A page outside the languages would otherwise be under no tag, and a term of every language has no address | Collections of every language together in the whole `.site` |
| 60 | The same term, author, year or month in two languages is a translation where both have a page. A term is the same if its address is | – | Matching `wine` to `vin`, which nothing says |
| 61 | The pages of collections are in the sitemap; the later pages of a section's list are not | They show nothing that the pages they list do not, and are reached from the first | – |
| 62 | A term that has a page has a feed, `feed.xml` beside it. Authors and years have none | A reader follows a subject | – |

<!-- languages -->

| # | Decision | Why | Rejected |
|---|---|---|---|
| 63 | A link from the top of the site, `/guide/`, is to the page with that address in the page's own language, then to what is at the address itself, then to the default language's. A relative link that finds nothing looks in the same languages | A translated page can keep the links of the original, and a page not yet translated is linked to instead of being broken. To link to another language on purpose, name its file: `../en/guide.md` | The Scala juicer's rule, the address as written alone |
| 64 | What a language has of its own is set in `[languageSettings.<code>]`, over the site's settings in `.site` on its pages, a table a key at a time, and its `nav` too. A setting that places or reads the whole site is an error there | The Scala juicer has none. `languages` is already a list, so it cannot also be a table | `[language.<code>]`, too near to `languages` |
| 65 | `.site.pages`, `.site.root` and `.site.toc` are those of the page's language; `.site.pagesByPath` has every page. A page in no language, and a template that is not a page's, see every language, with the default one's home as `root` | An address belongs to one language already. A sitemap needs all pages | The Scala juicer's `.site.pages`, of every language |
| 66 | `i18n`, `relLangURL` and `absLangURL` may leave out the language, which is then that of the page being rendered, in a partial and a shortcode too | A shortcode has no `.page` to ask | – |
| 67 | A code that is not one of `languages` adds nothing to an address | On a site with one language `relLangURL .site.defaultLanguage` led to `/en/`, where there is nothing | The Scala juicer adds any code |
| 68 | Translations are matched by their names as addresses have them, not as the disk does: `en/01-guide/a.md` and `fr/guide/a.md`. A page outside the languages is no translation | A leading number is only for ordering | The path on disk |
| 69 | A language with no home page is changed to at its first page, and one with no pages is not offered, with a warning | The Scala juicer sends both to `/` | – |
| 70 | A language's home has no parent, even with a page above it | Sections stay in a language | – |
| 71 | A layout for a section, `layouts/guide/`, is for it in every language, and `layouts/fr/guide/` is nearer. A `permalinks` pattern is by the section in the language too, and the language's part of the address stays before it | They would otherwise be written once for each language | The Scala juicer's rule, where the first directory is the language |
| 72 | A code that cannot be in an address, two that differ only in case, and a `defaultLanguage` that is not one of `languages` are errors | – | – |
| 73 | The files beside pages are published if any page of their directory is | A file belongs to a directory and not to one page, so one used only by a draft among published pages is published | Leaving out what only a draft links to, which a gallery of `.page.assets` could still want |
| 74 | A hidden file, such as `.DS_Store`, is not published from beside a page. Where the content directory is the site itself, neither is a kind of file that is not static, such as `.conf` | They would be in galleries, and settings would be public | The Scala juicer publishes them |
| 75 | Two files beside pages in one place, or one at the address of a page, are an error naming both. One over a static file is a warning | As for pages (24) | – |
| 76 | `.page.assets` has addresses encoded, `Photo%201.JPG` | They go into `href` as they are | The Scala juicer writes the space |
| 77 | A language's home has a feed of all its pages, and the site's own feed is the default language's where that is at the top, else of every language. Titles are those of `languageSettings` | A reader of one language should not be sent another | The Scala juicer's one feed of all, and `/fr/feed.xml` with only the pages at the top of the language |
| 78 | `search.json` has each page's `lang` where it has one | So that a theme's search can keep to the reader's language | – |
| 79 | The sitemap leaves out a translation that is `noindex` | An alternate should be a page that may be indexed | – |

<!-- media -->
| 80 | What `[assets]` lists is built whether or not a template asks for it. A build removes what the last one made and this one did not, such as a file with an old fingerprint | A style sheet may be reached by its address, or from another | Building only what `asset` is called with |
| 81 | Assets are made in memory before any page, and written with the site. A mistake in one stops the build with the last site as it was | A template has to know the fingerprint | – |
| 82 | An asset replaces a theme's static file, or the one it is made from, in silence; one of the site's own with a warning. An asset at the place of a page is an error | A theme carries its style sheet ready-made for sites that do not build it | – |
| 83 | For `sass`, the site and its themes are laid over each other as one tree | A site replaces one partial of a theme's by having a file of its name | – |
| 84 | Without `sass` the address is still given, with a warning; without `esbuild` a script is copied as it is, with a warning, unless it is in a language browsers do not run | A theme's ready-made file may be there, and most scripts work unbundled | An error |
| 85 | A fingerprint is 16 hexadecimal digits of FNV-1a, and `asset` gives an unknown name back unchanged | It tells versions apart and guards nothing. The Scala juicer gives the name back too | – |
| 86 | A mistake in `[assets]` or `[images]` is an error at its line. An unknown table in `[assets]` is a warning | – | The Scala juicer ignores a wrong value in `[images]` |
| 87 | Copies of images are in `<destination>/<cacheDir>`, wherever the site is built, and their names hold a hash of the image and of what was asked for | The cache and the published files are one, so nothing is copied twice | A cache beside the site |
| 88 | A copy is written as soon as it is made, and entered in `.juicer-files` before that. The next build that succeeds removes each copy it did not use, those of failed builds included | A failed build does not lose minutes of work, and nothing is left for ever. A copy is of juicer's files like any other | Clearing the cache by age or size |
| 89 | A bare name in `imageDims`, `imageVariants` and `srcset` is looked for beside the page being rendered, in partials and shortcodes too, then among what is published, then in the site. What an earlier build left in the destination is not looked at | A build should not depend on the one before it | – |
| 90 | The addresses these give have the base path and are percent-encoded; an image beside a page has its own address, with its language | They go into `src` and `srcset` as they are, where a space ends an address | – |
| 91 | Transparency becomes white in a JPEG copy | JPEG has none | Black, which is what dropping it gives |
| 92 | The quality of AVIF is four fifths of the `quality` set | At the same number AVIF looks better and is larger than it need be | A setting for each format |
| 93 | An image of more than 268,435,456 pixels has no copies, with a warning | Its samples take a gigabyte | – |
| 94 | GIF and SVG are used as they are | A copy would lose the animation, and SVG has no size to change | – |
| 95 | An image that is not sRGB is converted (97); this was a warning until gap 15 was closed | – | – |
| 96 | A copy in the original's format has that format's one extension, so a copy of `photo.JPEG` is a `.jpg` | Some servers know a file's type only by its extension in small letters | The Scala juicer's, which keeps `.JPEG` |

<!-- colour -->
| 97 | Every copy is in sRGB, those in AVIF too. The pixels are converted before they are made smaller | Every format and browser shows it alike, and no profile has to be carried. A screen with more colours shows them in the original, which is still the largest copy in its own format | Display P3 in AVIF, whose copies would then differ from the WebP ones beside them |
| 98 | An image whose profile shows sRGB's colours, by `same_as`, is not converted, whatever the profile is called. One with sRGB's primaries and a plain gamma of 2.2 is | It is 6 away in CIE Lab in the darks, where 1 can be seen | Taking it for sRGB, as juicer did |
| 99 | In a PNG, `cICP` goes before `iCCP`, that before `sRGB`, and that before `gAMA` with `cHRM` (PNG, third edition, table 1). `cHRM` without `gAMA` is ignored, and `gAMA` alone, within a twentieth of 1/2.2, is sRGB | The specification does not say what one of the two alone means; this is what Chrome 159 does | – |
| 100 | The curves of video (codes 1, 6, 14 and 15) are the power 2.4 in a PNG and sRGB's in an AVIF | Chrome shows them so. In AVIF they come mostly from programs for video that were given an sRGB image | One rule for both, with copies that differ from the image in one of them |
| 101 | An HDR image (PQ or HLG, by its codes or by those in its profile) is used as it is, with a warning | Its brightest light has no place in sRGB, and which of the ways to fit it in is right depends on the picture | A tone curve of juicer's own |
| 102 | A profile that is broken, or for another kind of pixel, a colour code that is not known, and a `cICP` that a PNG cannot have are warnings, and the image is used as it is. A profile for colours on a grey image is followed | The colours of a copy would be a guess, and the browser makes its own of the original | An error, which would stop a site for one photo |
| 103 | A CMYK JPEG with Adobe's mark and no profile has copies in the colours browsers show, each ink times black. With a profile, or without the mark, it is used as it is, with a warning | The decoder does not give the inks (gap 16) | Leaving out the profile, whose colours are far from these |
| 104 | A grey profile is followed, also where Chrome does not (it ignores one in a PNG) | It says what the numbers mean, and macOS follows it | – |
| 105 | PNG and AVIF copies say that they are sRGB, in 13 bytes and in the codes AVIF has anyway. JPEG and WebP copies say nothing | They could only with a profile, and are taken for sRGB without one | – |
| 106 | A cropped AVIF has the size of the part shown, and its own-size copy in AVIF is made anew | Chrome 159 ignores the crop and shows all of the file, so the file itself would be out of shape at that size | The file itself, as for other images |
| 107 | Images are made smaller in linear light and with premultiplied alpha, as before | Half black and half white pixels keep their light: 0.266 before and after, against 0.108 when the numbers are averaged, which showed as a grey far too dark. On a photo the two differ by 1% in light. It takes 19 ms against 14 for 12 megapixels | Averaging the numbers |
| 108 | A copy's name holds a hash of the image, the format, the quality and `RECIPE`, a number that goes up when copies come out differently. It is 2 now, so all copies are made again once | None made before is taken for one made now | The version of juicer, which would make all copies again at each release |
| 109 | An image is decoded and converted once, and up to four of its copies are made at once | Ten Display P3 photos of 12 megapixels take 9 to 10 s and not 16 to 19, with the same files | All images at once: templates ask for one at a time and an error belongs to the one that asked, so the work would have to be put off until the pages are done |
| 110 | A build holds a lock on a file in its `.juicer-build…` directory, and the next one that writes a site removes each such directory whose lock is free | The system frees the lock however a build ends, also by `kill -9`, and a build of `serve` that is running keeps its own | Going by age, or by a process number, which another program may have by then |

<!-- outputs -->
| 111 | A static file or a template of the site's or a theme's at the place of a generated file is used instead of it, in silence | It was put there on purpose | The Scala juicer writes its own over it, except `robots.txt` with `robots = false` |
| 112 | `noindex: true` keeps a page out of the sitemap, and not out of the search index or the feeds. One that is neither true nor false hides the page too, with a warning | As the Scala juicer has it; a site's own search is not a search engine. Themes write the `noindex` tag for any value | Listing the page, which its author wanted hidden |
| 113 | In a feed the pages without a date come last, in reading order, and have the time of the build, as has a feed without any date | Atom wants a time. What a file system says of a file changes with every checkout | The Scala juicer puts them first, against its own description |
| 114 | A feed's `content` has an `xml:base`, and its `summary` is plain text | The links in a page are from the top of the site or within the page, and lead nowhere from a feed reader. `summary` without a type is text, so markup in it would be shown | Rewriting every link in the HTML |
| 115 | The addresses in the sitemap, the feeds and redirects are percent-encoded | The sitemap protocol asks for it, and an `audio:` with a space is no address | – |
| 116 | Control characters are left out of XML | XML cannot hold them, even as references, and one makes the whole feed unreadable | U+FFFD in their place |
| 117 | An alias at the place of a page, of a generated file or of another page's alias is an error; at that of a static file or a template it gives way, with a warning | A reader could reach only one | The Scala juicer writes the redirect over the page |
| 118 | An alias that differs from a taken address in case alone is left out, with a warning | On a disk that ignores case it would replace the page with a redirect to itself, and a site should come out the same everywhere | An error, which would stop sites that build today on Linux |
| 119 | An alias that is a whole URL, has a query or a fragment, or holds `..` is an error at its line; so is one that is not a string | It would be a redirect that never works | The Scala juicer makes directories of such names |
| 120 | An alias that ends in `.html` without a slash is that file | It is what the old address asked for | The Scala juicer's directory `old.html/` |
| 121 | A `baseURL` that is not a whole address is a warning | The sitemap and feeds then hold addresses that nothing can follow | An error, as the pages themselves work |
| 122 | `ogTags` takes the words of a `summary`, which is HTML | An `&` in it was escaped twice | – |

<!-- serve -->
| 123 | `serve` always builds again and reloads the pages. `-L` is accepted and changes nothing | It is what the command is for, and older scripts give `-L` | The Scala juicer's rule, where nothing is watched without `-L` |
| 124 | A page is told to reload when its version differs from the site's, and versions begin at the time in milliseconds | A page from before a restart then comes right, even if the clock went back | Counting from 0; "greater than" alone |
| 125 | A page is also told the number of the failure since the last good build, and its text, which it sets as text | One question serves both, and a second error replaces the first | An error page in place of the site |
| 126 | A hidden page asks every two seconds, and only a visible one waits for its answer | A browser opens six connections to a server, so six open tabs would keep a seventh from loading | The Scala juicer's wait in every tab |
| 127 | A mistake in the site when `serve` starts does not end it. It serves what an earlier run built, or the error if there is nothing, until the site builds | The author mends the file and goes on | Exiting with 1 |
| 128 | A build waits until nothing has changed for 100 ms, and for 1 s at most | One save is several changes; a program that never stops writing should not keep the site from being built | – |
| 129 | What is watched is worked out before each build: the site, the directories its settings name, its themes, and where symbolic links lead. A linked file, and what is not there yet, are looked at twice a second | A build reads all of them, and a tree cannot be watched before it exists | Watching the site's directory alone |
| 130 | A file that holds what it did at its last change causes no build | A program that a build runs may write a source again as it was, and the builds would have no end. The first such write causes one | Passing over all changes made during a build, which loses the author's |
| 131 | Passed over are the destination, `publicDir`, `excludeDirs` but for what the site reads in them, `.git`, and names that editors and macOS use for their own files, `.tmp` and `.bak` among them | None changes the site, or not for its author. A static file so named is published with the next build | – |
| 132 | A `Host` is answered if it is an IP address, `localhost`, or the name given to `--host`; any other, or none, gets 403 | Another website can have its own name lead to this machine and so read the site, but not a number | Checking `Origin`, which a plain page load does not send |
| 133 | `baseURL` is used as it is, so links written with the whole of it lead to the published site | The files written are the ones that get published | Putting the preview's address in, as Hugo does, which has led to sites published with links to `localhost` |
| 134 | A port in use is an error that names it and `--port` | The address in the browser and in `-b` stays what was asked for | The Scala juicer's next free port |
| 135 | Before it listens, `serve` tries the port on 127.0.0.1 and `::1`. If another program answers, it warns, and gives its own address as 127.0.0.1 | On macOS both can listen, and `localhost` may lead to the other | Refusing to start |
| 136 | Ctrl-C is not handled, so the system ends the program at once, during a build too | A build that is stopped leaves nothing that the next one cannot deal with, bar its work directory, as with `build` | A graceful stop, which would wait for a build |
| 137 | An address of a directory without its last slash leads to the one with it | Links in the page count from there, and servers of static files do the same | The Scala juicer's answer with the page, whose relative links are then wrong |
| 138 | A file is served if, with all links followed, it is in the destination; `.git` and juicer's own files there are not | – | – |

<!-- themes -->
| 139 | The themes are in `themes/` and the documentation and demos in `docs/`, which reach them with `themeDir`. The tests read the themes themselves, so `testdata/themes` is gone | One copy, checked as it is shipped | `docs/themes`, as in the Scala repository; a second copy for the tests |
| 140 | No grammar is copied: the highlighter carries all that the documentation and demos use, and Java's and HashiCorp's are used nowhere | Decision 19 | – |
| 141 | A `noindex` that is not true or false is an error at its line, in a page and in a `cascade`, as a `draft` is. This replaces the second half of 112 | Text such as `"false"` hid a page whose author wanted it found | The warning of 112 |
| 142 | A page of `.site.toc` has its `title`, and `juicerdocs` makes the sidebar of a site with `nav` from `.site.toc` | The program has already found each page in the reader's language, and where a permalink moved it. The theme worked addresses out again, and got both wrong | Mending the template's own search |
| 143 | `.site.feedURL` is the feed that a page's `<link>` names: that of its language if there is one, else the site's; absent with `feeds = false` | Only the program knows which languages have a feed | `relLangURL '/feed.xml'`, which leads nowhere for a language that has only a home page |
| 144 | `juicerdocs` styles GitHub's five alerts alone. The Scala juicer's own classes, and its `[!INFO]` and `[!DANGER]`, are gone | Markdown no longer makes them | Keeping both sets of names |
| 145 | A `button` whose address begins with `/` is given the site's base path | It led out of a site that is not at the top of its host | – |
| 146 | A theme links to tags with `relLangURL` and `slugify`, in `juicerblog`, `juicercook`, `juicerpodcast` and `juicerwiki` | Each language has its own tags (58) | – |
| 147 | The search of `juicerdocs` shows the pages of the reader's language and those in none | – | Pages of every language, the reader's first |

<!-- docs-compare -->
| 148 | A heading that ends with `{#id}` has that id, in any page, and a slug is numbered past it. This replaces the part of decision 1 that is about ids; classes and `key=value` stay dropped | fettle's documentation came to have 293 of them after decision 1 was made, one for each error code among them, which links from elsewhere name. Without this each showed its braces and lost its address | Raw `<a id="…">` before 293 headings, which the table of contents and the search would not lead to; waiting for an extension in the markdown package, where this can move |
| 149 | The words of a summary, which `ogTags`, the feeds and `search.json` have, take `<N>` in backticks as text. The backticks stay | The themes run a summary through `markdownify`, so its code is code; `` `<N>T` is an array `` came out as `` ` T` is an array `` | Reading the whole of a summary as Markdown, which would take the `*` of a derived one, already words, for emphasis |
| 150 | A site sets `slugStyle = "github"` and mends its links while the Scala juicer still builds it. The setting is allowed here and says nothing | The Scala juicer knows it, and then gives the sysl, texish, fettle, avin and turbine docs the very ids this one does, so the change of program moves no anchor | Changing the anchors and the program at once; pinning each old id with `{#id}`, which GitHub shows |
| 151 | At the change-over a site keeps the themes it has. fettle's are those of `464dbd7`, so it can take the ones here with it; for sysl, texish, avin and turbine they are a new look, and come after | With its own themes a site looks the same, but for curly quotes, `\|` in tables, code that is now coloured and pages in the order of their weights | New themes and a new program at once, where a difference could come from either |

<!-- themes-shows -->
| 152 | The home page of `juicergallery` has the galleries in the order of their dates, the newest first, as its documentation says | Sections of one weight are in the order of their names, which said nothing of the date. The Scala juicer has them in whatever order it read the directories | The order of names; `sortBy` for sections too, which would move every site's sidebar |
| 153 | An address in `juicerlanding`'s settings that begins with `#` leads, from the bars above and below every page, to that part of the home page in the reader's language, and from the home page's own sections to that part of the page. Any other is given the base path | "Start free" led nowhere from every page but the home page | – |
| 154 | A photo in `juicercook` and `juicergallery` may be only a path, as their documentation says | The templates asked a text for its `src`, which stops the build in both versions | Taking it out of the documentation |
| 155 | The addresses that `juicercook`, `juicergallery`, `juicerlanding` and `juicerportfolio` give to search engines as JSON-LD are whole, with the base path | A path alone names nothing outside the site, and these lacked the base path too | – |
| 156 | GitHub's alerts have a coloured rule at their side in these four themes, whose Scala versions show them as plain paragraphs | A reader could not tell a warning from the text | `juicerdocs`' boxes with icons, which do not go with these themes |
| 157 | The recipes for mains in `juicercook`'s demo are in `mains/`, with aliases at their old addresses, and `juicerlanding`'s demo leads outside itself for the documentation and the sign-up that it does not have | The demos linked to pages that do not exist | Taking the links out, which would change how the demos look |

<!-- themes-posts -->
| 158 | `juicerblog`, `juicerchurch`, `juicercafe` and `juicerpodcast` link to their own pages, such as `/about/` and `/events/`, with `relLangURL`. An address that a site writes in its settings or a page, such as one in `topnav`, goes through `relURL` | The theme knows that its links are to pages. An address in the settings may be a file's, and each language can have its own | `relURL` for all, which leads to the default language |
| 159 | The footer of `juicerblog` links to the feed unless feeds are off. It is one word more than the Scala version shows | The link depended on `feeds`, which a site has no need to set, so it was never seen | – |
| 160 | Images and sound named in settings and front matter, such as `avatar`, `photos` and `audioURL`, go through `relURL`, and through `absURL` in the structured data, whose other addresses are whole ones too | They led out of a site that is not at the top of its host | – |
| 161 | These themes style GitHub's alerts with one rule and one colour for each kind, mixed for border and ground | They had no styles for them | A copy of the rules of `juicerdocs`, with its icons |
| 162 | A post with highlighted code may show a shorter reading time than before | The Scala juicer counts each coloured piece of code as a word | – |
| 163 | The calendar of `juicerchurch` says `December` | The released Scala binary says `M12`, as it has no names of months | – |

<!-- themes-books -->
| 164 | `juicerstudy` styles GitHub's alerts as 156 does, and its `figure` keeps a picture's shape | The Scala version shows alerts as plain paragraphs and stretches a picture whose size is written on it | – |
| 165 | The searches of `juicerstudy` and `juicerwiki` show the pages of the reader's language and those in none, and the name of the site leads to the home page of that language | As in `juicerdocs` (147) | – |
| 166 | `juicerwiki` styles GitHub's alerts as 156 does. The Scala version shows them as plain paragraphs | A reader could not tell a warning from the text | – |
| 167 | The addresses that `juicerstudy` and `juicerwiki` give to search engines are whole ones (155) | – | – |
| 168 | A template has `.toc.headings`, the same list as `.tocList` | The documentation names it, and a site's own layouts may use it | Leaving it out, which shows an empty list without a word |

<!-- tidy -->
| 169 | A page without a `date` has none in templates: `date`, `dateISO`, `dateLong` and `dateShort` are absent, also where front matter writes one of the last three itself. Sorting, archives, feeds and the sitemap, which has no `lastmod`, already took no account of its file's time | A file's time is that of the checkout, so ministries and undated galleries showed the day of the build. The documentation already said that `dateISO` is there only with `date:`, and that only a page with one is an `Article` or a `BlogPosting` for search engines, which now holds for the about pages too | The Scala juicer's file time; a setting that asks for it, which nobody has asked for |
| 170 | `:year`, `:month` and `:day` in `permalinks` still take the file's time for such a page | It is documented, and an address needs something there | An error at the page |
| 171 | The event lists of `juicerchurch` and `juicercafe` have an event without a date among the past ones | Their own comment says so, so that its author notices. squiggly refuses to compare a missing date, so the filters now ask for it first | Showing it as coming, with no day |
| 172 | Copies of images go to `juicer-images` by default, not `.image-cache` | From v4 on, GitHub's `actions/upload-pages-artifact` leaves out every name that begins with a dot (`--exclude=".[^/]*"` in its `action.yml`), so published pages lost their pictures. The next build removes the copies in the old place, which `.juicer-files` lists. A site that sets `cacheDir` keeps its own | `images` or `_images`, which a site or Jekyll may use; copying a cache into the site a second time |
| 173 | In a page's record, a setting that names a file beside the page has that file's address from the top of the site, percent-encoded and without the base path, as `/img/a.jpg` is written. It is so for `image`, `ogImage`, `cover`, `hero`, `heroImage`, `photos`, `gallery`, `audio`, `audioURL`, `videoURL` and `enclosure`, and in the feeds | A record is shown on other pages, where the bare name was looked for beside those (89); `relURL` and `ogTags` took it from the top of the site even on the page itself | A patch in each theme; every setting whose value happens to be a file's name, which would change titles; an address with the base path, which `relURL` would add twice |
| 174 | A name that a page inherits from a `cascade` is looked for beside the page, then beside each index above it. One that the page writes itself is looked for only beside the page | The index that wrote it owns it | – |
| 175 | `juicerlanding` escapes `codeSnippet` and `[code]`'s `snippet` | Its documentation shows them as plain text. A site that wrote `&lt;` itself to work round it now shows that | Highlighting them, which would change the look |
| 176 | The pictures of the demos' authors are initials on the themes' colours, drawn for them as SVG | They named files that were never there | Photographs |
| 177 | Up to 40rem wide, `juicercook` has its links below the site's name, on as many lines as they need | They ran off the screen | Hiding them behind a button, which needs a script |
| 178 | `juicerlanding` swaps the light and dark of the trust bar's logos on a dark page | Logos drawn for a light page were almost invisible there | A second logo for the dark page, which each site would have to supply |

<!-- ship -->
| 179 | 0.5.0 is for macOS on arm64, from macOS 15, and for Linux on arm64. x86-64 follows when sysl has a compiler for it | There is nothing to build it with (gap 6) | Waiting for it |
| 180 | A package is a prefix: `bin/juicer`, `share/juicer/themes` and `share/doc/juicer` | It unpacks into `/usr/local` as it is, and the formula installs it as it is | A bare program, as the Scala juicer's, whose themes and licences would have to be found elsewhere |
| 181 | The packaged themes are there to be copied into a site. juicer reads a site's themes in its `themeDir` alone, as before | A site is then built with the same themes on every machine, and an upgrade of juicer does not change how it looks | Falling back on the installed themes, with which a site would build for its author and fail elsewhere |
| 182 | The program is linked with the system's libraries, not with copies of its own | Homebrew and Debian mend a fault in libwebp or libavif without a new juicer | `--link static`, which Homebrew's and Debian's packages do not all have archives for |
| 183 | The packages are built on macOS 15 and Ubuntu 24.04, and tried on fresh machines: with Homebrew on macOS 26, Ubuntu 24.04 and 26.04, and without it on Ubuntu 24.04, Ubuntu 26.04 and Debian 13 | macOS 15 is the oldest that Homebrew supports fully, and Ubuntu 24.04 the oldest that has libuv 1.48 and libavif 1.0 | – |
| 184 | One workflow builds, tests, packs and tries the packages, for every push to `dev`, every pull request and every release. A release adds the publishing alone | Nothing but the publishing is done for the first time on release day | A release workflow with steps of its own |
| 185 | A tag is refused if it is not the version in `sysl.hocon`, or if the documentation shows or installs another, or if there are no notes in `docs/releases/`. The release is a draft until its files are attached | 0.3.0 of the Scala juicer went out saying it was 0.2.0 | – |
| 186 | The formula is made by the workflow and pushed to the tap by hand | The tap needs a token of its own, and the formula is tried by installing it in every run anyway | Pushing it from the workflow |
| 187 | `THIRD-PARTY-NOTICES.txt` lists each package with its version, and the build fails when the list is not what is used | Someone then looks at what a new version carries | A list kept by memory |
| 188 | The Pages recipe installs the package with its libraries on an Arm runner, and takes the address from `configure-pages` | It takes seconds, and a wrong `-b` was the commonest mistake | Homebrew, which is slower; building juicer from source |
| 189 | `markdownify` writes a blank line in a `<pre>` with `&#10;` for its end | In the body of a shortcode such as `steps`, code with a blank line fell apart there: what a shortcode writes is read as Markdown again, where a blank line ends HTML | Putting the HTML in after Markdown, as for deferred shortcodes, with which a template could no longer write Markdown |

<!-- summaries -->
| 190 | A template has `inlinify`, which makes Markdown into HTML that fits inside a line, and every theme writes summaries with it. It knows code, emphasis, struck-out text, links, images and the author's HTML, and makes one run of text of it all, with a space between paragraphs | The lists showed the Markdown as it is written, and `<N>` in code was lost as a tag | `markdownify` with its `<p>` taken off, which makes a list of `1. First` and has nothing to take off where there are two paragraphs |
| 191 | `inlinify` turns no quotation marks and finds no emoji, mathematics or bare addresses | A summary without markup comes out as it did | The pages' own extensions, which would have changed most lists |
| 192 | `unlink` puts what is in a link in its place, and the themes use it where a summary is inside a card that is a link. Everywhere else a summary keeps its links | A link may not hold another: a browser ends the card at the second | Taking links out of every list |
| 193 | A summary that is taken from the page is HTML in which Markdown finds nothing to mark, with `&#42;` for a `*` | A list cannot tell it from an author's, and `*args*` in a first paragraph would have become emphasis. A browser shows no difference | A second key in the record for one of the two kinds, which every template would have to ask for |
| 194 | The words of a summary, in `ogTags`, the feeds and `search.json`, are without all of its Markdown. This replaces "the backticks stay" of 149 | They are shown as text, in a search among other places, and 193 answers why 149 kept them | – |
| 195 | `plainify` is those words. The `<meta name="description">` of `juicercommon` and the JSON-LD of the themes have it | They had the Markdown and HTML as written, and a `"` in a summary ended the attribute | – |
| 196 | In `juicerapi` the second column of a table is set as a type only if another follows it | `sysl doc` writes three columns only for members, whose second is the signature. Its tables of modules, parameters and type parameters have two, and the second is prose | Asking for `code` in the cell, which prose has too; a class from the generator |

<!-- the website -->
| 197 | juicer.build is published by a release, last of all, from the pages of its tag and made by its own package. Between releases a dispatch of `site.yml` publishes a tag again, or the branch `stable`, cut from the last tag, with corrected pages | The site describes what can be installed, and no push to `dev` changes it | Publishing on every push to `dev`; a branch `stable` that every release has to be merged to, as before |
| 198 | Every push to `dev` and every pull request builds all of juicer.build with the package just made for Linux, in the workflow that a release runs too | A page or a demo that is broken is seen at once, and the site that a release publishes has been made this way before | A workflow of its own, which would build juicer a second time |
| 199 | `bin/build-site.sh` fails on any warning, and `tools/check_links.py` on any link, picture, style sheet, script or anchor within the site that leads to nothing, in the demos and between them and the documentation too | juicer checks the links written in Markdown, and not those that templates and shortcodes write. The site has no warnings, so none need be let through | A list of warnings that pass |
| 200 | The pages have no `CNAME` file. The domain is in the repository's settings | GitHub ignores the file where a workflow deploys | – |

<!-- links in shortcodes -->
| 201 | What `markdownify` and `inlinify` render in a shortcode's template is part of the page that calls it. A link or image in it leads where the same one outside the call does, by the rules of 27, 43 and 63, is reported as in 41, and makes a backlink | `[next](next.md)` in the body of a `tip` became `/next.md`, without a warning | The rule for layouts, from the top of the site |
| 202 | A relative link in a body is no longer taken from the top of the site: `guide/` on `/a/b/` is `/a/guide/` | It is so outside a shortcode. One that led somewhere only by the old rule is now reported | Trying the top of the site where the page's directory has nothing, which would give one link two meanings |
| 203 | In a deferred shortcode this holds for the arguments of the call, and for the body, which was always read with the page. Whatever else its template renders is from the top of the site | It sees `.page` and `.site`, where the Markdown is of other pages or the site's, as in a list of summaries | Taking all of it from the page that calls it |
| 204 | In a layout, `markdownify` and `inlinify` still take a relative link from the top of the site, though the page is known | A layout renders settings, data and the summaries of other pages, and nothing tells whose a text is. The page's own text comes to it as HTML with its links resolved | The page's directory, where one summary would lead to a different place from each list that shows it |
| 205 | A reference link in a body, or in an argument, finds a definition anywhere in the page, after those of the text itself. One defined only in a body is not known outside it, unless the template leaves the body as Markdown | The body is read by itself, so `[next][n]` stayed as text | Reading the page with the definitions of its bodies, which may be samples of code |
| 206 | The line of a link in a shortcode within another is that of the call whose template renders it, and a link that one call renders more than once is reported once. Warnings of links are in the order of a page's lines | It is the nearest line that is known (44) | The outermost call |
| 207 | A page has its address before its shortcodes are expanded, so a template has the finished address in what `markdownify` answers | Nothing about an address depends on a page's text | A mark in the HTML that is filled in later, which a template could see or cut |

<!-- what a site says of itself -->
| 208 | What `juicercafe` and `juicerchurch` say of a site comes from its settings, and a part without its setting is left out. The home page's panels are `summary` in `[working]` and `welcome` in `[visit]`, both Markdown for a paragraph; hours and services are in the footer only when they are set | The words of the demos were in the templates, so every site told its readers of wi-fi, childcare and opening hours that it may not have | General words in their place, which say nothing; a table of their own for each panel, beside the one that already holds the subject |
| 209 | The panel goes by its words, not by the page it leads to or the other keys of its table | Neither says anything to a reader of the home page | The panel's heading and buttons alone |
| 210 | In `juicerblog`, `juicercafe` and `juicerchurch` a link to a page is there if the site has that page, which `.site.pagesByPath[relLangURL '/visit/']` tells, in the reader's language. The link to the team or the authors goes by `.site.authorRegistry`, since those pages are not among the site's own | The engine knows it, so no setting has to say it again and be wrong. A draft does not count, nor does a page that another language has | A setting for each link; a navigation from the settings, as `topnav` in other themes, which every site would have to write |
| 211 | An address with parts left out has no comma in their place, and a map alone is enough for "Where to Find Us" | `[visit]` may now hold only a `welcome` | – |
| 212 | `darkMode = true` in the theme's own table turns the dark palette on: the reader's system, and a button at the end of the topbar's links. It is off by default | No site changes its look by an upgrade. On a telephone the button is beside the site's name, as the links may fill their last line and leave it one of its own | On by default, as in the other themes |
| 213 | The settings of a site's look, its `customCSS` and the start of the dark palette are in the partial `site-style` of `juicercommon`, which every page of nine themes has in its `<head>` | The pages of authors, tags and years and the 404 page had the theme's own colours whatever the site set | A copy in each theme |
| 214 | A light colour that a site sets is for the light palette, and for paper; a `Dark` one is for screens alone. Where the site has only the light one, the dark palette has a shade made from it (227). This holds in every theme, by the same partial | A site's own `:root { --brand: … }` came later in the page than the theme's dark tokens and took their place, so headings could not be read. Paper is light, and dark pages would print pale words on it | Raising the weight of the dark tokens in every theme, which would outweigh what a site's `customCSS` says of them; the theme's own dark colour, which is another brand's |

<!-- the podcast feed -->
| 215 | A site has a podcast feed, `/podcast.xml`, if it has a table `[podcast]`, whatever `feeds` says. `.site.podcastURL` is its address | The directories hold the address for years, so it is not a setting. A site without the table is as it was to the byte | A feed for every site with an `audio`; turning `/feed.xml` into RSS, which would change every reader's |
| 216 | Title, author, description and language come from the site where `[podcast]` has none. One that neither has, and `cover`, `category` and `explicit`, stop the build at the table | A feed without them is refused by the directories, days later. juicer cannot say for an author that a show is clean, nor guess that it is in English | Defaults, and warnings |
| 217 | A category is `"Arts > Books"`, or a list. One in other capitals is written as Apple has it, and an unknown one is a warning and is kept | It reads as Apple's list does. The list changes, and juicer should not stand in the way when it does | A table with `subcategory` |
| 218 | An episode's GUID is its `guid`, or else its file's path under the content, without language, extension and ordering number, with `isPermaLink="false"` | A listener's program that meets a new GUID downloads the episode again. This one stays when the domain, the title, the slug or the order changes, or a second language is added. It is unique in its feed, which is where programs look, and renaming the file is the one thing that needs `guid` | The page's address, which changes with the domain; a hash of the title or the recording |
| 219 | A page with `audio` and no `date` is not an episode, with a warning | Its time would be another at each build, as in the Atom feed (113), and Spotify asks for one | The time of the build |
| 220 | The size of a recording is read from the file where the page has none, and is put in the page's record as `audioLength`, with `audioType` from the extension, so that themes and the Atom feed have them too. A size on the page that is not the file's is a warning. An unknown size is 0, with a warning | RSS and Apple want both. 0 is what the RSS Advisory Board's profile asks for. Only in a site with `[podcast]`, so that no other site's output changes | Leaving `length` out, which RSS does not allow |
| 221 | `description` has the show notes in paragraphs, lists, links and emphasis, and `content:encoded` has them whole; both with whole links. Notes of over 10,000 characters have the summary and a link as `description` | Those tags are what Apple shows, and that is its limit. PSP-1's is 4000 bytes, which would take the notes from more listeners | The summary alone; cutting the notes short |
| 222 | An episode's `image` that is not square is left out without a word, and a square one that breaks Apple's rules is a warning | A wide picture is for the page, and the show's cover stands in for it | A second key for the artwork |
| 223 | `podcast:transcript` is for the files in `transcriptFile`. The theme's `transcript` is not in the feed | The tag wants a file in one of five formats, and `transcript` is Markdown in the page | The page's address as a transcript |
| 224 | Each language with episodes is a show with its own feed, and `podcast = false` under a language leaves it out. `guid` and `newFeedURL` are not passed from the site to the languages | A directory lists a show by its one language | One feed of every language, as `/feed.xml` is where no language is at the top |
| 225 | There is no `podcast:guid` unless `guid` gives one, and no `itunes:owner` without `owner` | The first is for the life of a show, and one made from the address would change with it. The second publishes an e-mail address | Making it from the feed's address |
| 226 | `juicerpodcast` says "Show notes" and "episode" only on a page with `audio` | It said so of an about page | – |

<!-- the colours of a site in dark mode -->
| 227 | The shade for the dark palette keeps the hue of the light colour, at an OKLCH lightness of at least 0.78, and 0.87 for `brandStrong`, which is what links under the pointer have. Its chroma is held to 0.14 and 0.1 unless the colour is light already | Measured in Chrome on the grounds of every theme with near-black, blues, reds, green, yellow and light blue. At 0.75 with the full chroma a pure blue fell to 4.2:1, since the browser cuts what the screen cannot show | A lightness of 0.75; mixing with white, which gives no known lightness; the theme's own colour |
| 228 | `brandSoft` becomes its hue at 0.78 with three times the chroma, and at most 14 % opaque | It is a ground. The pale colours that sites set there have so little chroma that a tint of them is grey | A light colour, on which light words are lost; a tint of `brand`, which the site did not give for it |
| 229 | The shades are custom properties of their own, `--derived-brand` and so on, and each theme's dark palette reads them with its own colour as the fallback | A site's `customCSS` overrides the dark palette just as before, whatever the weight of its selector, and a browser without relative colours has the theme's | Setting `--brand` for dark mode in the page, which would win over a site's `[data-theme="dark"]` rule |
| 230 | `juicerlanding` and `juicerpodcast` have `--on-brand` and `--on-accent` for the words on their buttons. They are white, and with a shade near-black or white by the lightness of the ground | White on a shade is 2:1. The other themes write such words in a dark colour in dark mode already | Changing the words for the theme's own dark colours too, which would change every site |
| 231 | `juicerdocs` prints black on white whatever a site sets, so the weight of that rule is raised | The site's light colours have more weight than before | – |
| 232 | `fontMono` works in `juicergallery`, whose default is now the browser's own monospace font, which code had there. `brand`, `brandStrong` and `brandSoft` of `juicergallery`, `brandSoft` of `juicercook`, `brandSoft` and `fontSerif` of `juicerpodcast`, and `accent` of `juicerlanding` and `juicerportfolio` are out of the tables of keys, and the pages say that nothing shows them | No place in those themes has the same colour or face under another name, so using them would change how sites look | Putting them somewhere; taking the keys away, which a site's `customCSS` may use |
| 233 | `--border` of `juicerchurch` is its `--rule` | It is the colour of the theme's other lines, in both palettes | A colour of its own |
| 234 | The name of a series in `juicerblog` and the caption of the hero's picture in `juicerstudy` have the colour of the text around them, as they have always been shown | Their style sheets named variables that do not exist. A test now looks for such names in every theme | The fainter colour that the names suggest, which would change how sites look |

<!-- what the themes say of a page -->
| 235 | `.page.summaryGiven` tells whether a page's front matter has a summary, its own or one that it inherits. Every layout that shows the summary of its own page above the text goes by it, and lists, cards, descriptions and feeds have the derived one as before | A summary taken from the text stood there twice, on every page without one. What stands before `<!--more-->` is in the text too, so it is not given | No derived summary at all, which would empty the lists; `.page.summary` empty on the page itself, so that one name would mean two things; comparing the two texts in a template |
| 236 | In the breadcrumbs, for search engines and for readers, a page without a title goes by its slug and the home page by the site's title. The list for search engines is the partial `breadcrumbs-jsonld` of `juicercommon` | The copies in eleven themes were one text in two states. The site's title for any page without one, as three themes had it, gave a section the name of the site | A warning, since a page without a title is allowed; the address as the name |
| 237 | `.site.pages` is in reading order, in which `.page.next` goes through the pages | It was in the order of the files' paths, which no page said, so `juicerportfolio`'s grid and the menu on `juicercafe`'s home page left out of account the `weight` that orders the same pages everywhere else | Sorting by `weight` in the two templates, which mixes the pages of several folders and cannot say "those without one last" |
| 238 | `durationLong` writes a length of time for readers, `42 min` or `1 h 5 min`, and `durationISO` in ISO 8601. They read what the podcast feed reads. Any other text is shown as it is, and is not in the structured data | `min` and `h` are read in every language that uses Latin letters, so no words by language are needed. Seconds over whole minutes are left out, and shown alone under a minute | A key of the record beside `duration`, which would have to be made for each name that a theme gives a length of time; rounding up |
| 239 | `juicercook` shows its times by the same function | `PT45M` was the same fault there | Leaving it as written |
| 240 | The home page of `juicerpodcast` lists the dated pages with `audio`. The page of a tag or a season has them all, and calls them pages if one has no `audio` | A tag or a section is of whatever its author put in it | Leaving pages without `audio` out there, where no other page would lead to them |
| 241 | The posts of `juicerblog`'s demo are in `content/posts/`, with a page that lists them | `[permalinks]` goes by the folder, as it says, and the posts were in none. The engine was right. The list shows what `paginate` and `sortBy` do | Taking the setting out, which leaves the demo of the blog theme without permalinks; a pattern for pages at the top, which would move the about page |
| 242 | `juicer serve` knows the types of what a site of recordings, documents and calendars has. `.m4a` is `audio/mp4`, its registered type, and the podcast feed keeps `audio/x-m4a`, Apple's name for it | A browser may not play what comes as `application/octet-stream`, nor show such captions | One table for both, since the feed's is Apple's |

<!-- the order of a section -->
| 243 | A section has one order, that of its `sortBy`, in `.section.pages`, `.page.pages`, the paginator and its part of `.site.pages`. Pages with a `weight` are first in all three orders | Only the paginator went by it, so of twelve themes one honoured the setting that seven demos make | A second list beside `.section.pages`, which every layout would have to choose between; sorting in the themes |
| 244 | In a section by date, `.page.prev` is the older post and `.page.next` the newer one, and they end with the section | "Older" and "Newer" are read so on every blog, and the list has the newest first, so the links go through it backwards. The page of the next section is not older or newer | The neighbours in the list, with which "Next" leads into the past; going on into the next section |
| 245 | Those links go by the date alone. A post with a `weight` is at the head of the list, and between its neighbours in time in the links | The words on the links are of time, and a post pinned in March is not newer than one of December | The list backwards, weights and all |
| 246 | A page without a date, a `static` one and the index stay in the reading order of the site, which passes over the posts. In the lists, those without a date are last, as elsewhere | They are what `.site.posts` leaves out: they have no place in time. A site of undated pages, such as a menu by weight, reads as before under `sortBy = "date"` | Undated pages as the oldest, which calls them older than what they may be newer than, and turns a menu round; no links at all, which leaves them without a way on |
| 247 | A section by title is read through in that order, from the section before into the next | The alphabet has the direction of reading, so nothing sets it apart from "weight" | Ending with the section there too |
| 248 | `sortBy` does not order the sections in a section, which are by weight and then by folder | They are the structure of a site, and its menus and sidebars are made of them. `juicergallery`, whose galleries are sections, puts them by date itself | Ordering both, so that a date in an `_index.md` moves a sidebar |
| 249 | `.site.toc` follows an explicit `nav`. Without one it is in reading order, as `.site.pages` and the links to the previous and next page are | A sidebar in one order beside links in another sends the reader to and fro, and `weight` is there to be heeded | The order of the files for sections by weight, as in the Scala juicer: it changes no site, and ignores `weight` |
| 250 | Equal dates are by path and equal titles by file name, and the links go through posts of one moment in the list's order backwards | The paginator had it so | – |
| 251 | Each language has its own `sortBy`, a section's wins over it, and a directory without an index has its language's. A wrong one in the settings stops the build even where no index shows a list | The order is the section's, not that of a list on its page | – |
| 252 | `.section.sortBy` tells a layout which order it has | What is "upcoming" has the soonest first and what is past the latest, so the event lists of `juicerchurch` and `juicercafe` turn the first round where the order is by date. `juicerblog` says "Previous" and "Next" of a page without a date among posts | `.site.events` for the upcoming, which would change the sites that set nothing; `.site.sortBy`, which knows nothing of a section's own |

<!-- dark colours: words on them, paper, and the calendar -->
| 253 | In dark mode the words on the buttons of `juicerlanding` and `juicerpodcast` are near-black or white by the lightness of the ground that is there, in the theme's own palette too. The style sheet works it out from `--brand`, `--brand-strong` and `--accent`, and `--derived-on-…` is gone. This takes the place of 230 | White was 3:1 on the theme's own indigo, 1.5:1 on the indigo of the pointer and 2.2:1 on the coral. A colour from `customCSS` is followed as well as one from a key | The same variables from the page in more cases, which would miss `customCSS` |
| 254 | The lightness is CIE L*, with the turn at 49.5, where black and white are read equally well | At OKLCH 0.6 white was kept on greens and greys where it is 4:1 | OKLCH, whose lightness is further from what the contrast is reckoned by |
| 255 | The closing band of `juicerlanding` has variables of its own, `--band-from`, `--band-to` and `--on-band`. In dark mode its words are near-black, and its two colours are raised to an OKLCH lightness of at least 0.68, that of the theme's own indigo | One colour of words has to be read on both ends. Any colour that is a readable link on the dark page is about that light already. The least of 1500 pairs of colours in Chrome was 5.5:1, and 4.7:1 under the pointer | Words by the lightness of one end, which are lost on the other where a site sets only one of the two; a band of one colour |
| 256 | The dark palette of every theme is in `@media screen`, with the weight of its selectors as it was | Paper is light. A site's own `[data-theme="dark"]` rule wins where it did, and is for paper too unless it is in `@media screen` itself | `:root[data-theme="dark"]`, as in `juicerblog`, which would win over such a rule; the light palette once more for print |
| 257 | A day of the calendar shows up to two lines of an event's time and three of its title, the time above the title. The link's `title` has both whole | A column on a telephone is 48 pixels wide, so one line is five letters. The link leads to the event's page, for those without a pointer | Dots without words on a telephone; a list of the days there, which is another layout |

<!-- light colours: words in them and on them -->
| 258 | `--brand`, `--brand-strong`, `--accent` and `--leaf` have a `-deep` one each for words, and for the ground under light words. The colour itself stays for borders, shapes and pictures. So in `juicercafe`, `juicerchurch`, `juicerpodcast`, `juicercook`, `juicergallery`, `juicerportfolio` and `juicerblog`, for the colours that each has in words | Caramel, lime and coral are what the themes look like, and 2.6 to 3:1 as words. The names that sites set keep their meaning | A darker colour in the theme's palette, which loses its look and leaves a site's pale colour pale; a deeper shade in the page's own style, as 229 rejects for dark mode |
| 259 | The style sheet works the shade out with `lch(from var(--accent) …)`, so it follows a key and `customCSS` alike, and a site can set `--accent-deep` itself. A browser that cannot has the colour itself, as before | 253's reason. A fixed fallback of the theme's own would drop the colour that a site sets | A partial as `derived-colours`, which sees only the keys; the theme's own hex as the fallback |
| 260 | The shade has a CIE L* of at most a number from 39 to 48, by the grounds that the colour stands on in that theme, and its chroma goes down as L* + 16 does. A colour below that is untouched | The contrast is reckoned by L*. In step the three primaries lose the same share of their light, so the hue stays and no shade is outside what a screen shows, where a clipped one would be lighter than reckoned. With yellow, light blue, pink and a full blue in all four keys, one pair in Chrome is under 4.5:1: the full blue on a chip of `juicercook` under the pointer, at 4.4 | OKLCH at a fixed chroma, which is clipped; one L* for every theme, which would change the terracotta, sage and amber that can be read already |
| 261 | In `juicercafe` `--brand-strong` is held to an L* of 28, and the words in the accent on it, the footer's headings and the month on an event's page, have `--accent-light`, made as 227 makes the dark palette's | Caramel on dark roast was 3.96:1, and needs to be lighter there and not deeper | Those words in `--brand-soft`, as the rest of the footer |
| 262 | `--ink-faint` is deeper on a light screen in `juicercafe`, `juicerchurch`, `juicerpodcast`, `juicercook`, `juicergallery`, `juicerportfolio`, `juicerwiki` and `juicerblog` | It was 3.2 to 4.4:1 on the grounds it stands on, in dates, labels and footers | `--ink-soft` in those places, which leaves no difference between the two |
| 263 | An event that is over is paler by its colours and not by `opacity`, in the dark palette too, and the time of a sermon's recording has `--ink-soft` in the dark | Opacity takes from every contrast in the card. The dates were 2.2:1 in light and 3.5 in dark mode | A weaker opacity, which hardly shows |
| 264 | The caption on a photo has a dark ground from its first line on, with a soft edge above it, on a light screen | White words at the pale end of the gradient were 1.6:1 on a light picture | A shadow around the letters; a plain dark bar |
| 265 | All of this is in `@media screen` and off in the dark palette. Paper has every colour that it had | Neither was to change | The deeper shades on paper too, which would be read better there as well |
| 266 | The faintest ink of the dark palettes of `juicercafe`, `juicerchurch`, `juicerportfolio` and `juicerwiki`, and the language on `juicerlanding`'s code, are a little lighter | They were 3.6 to 4.4:1 on the tints that they stand on | A shade for tints alone, which is one more name for a difference that nobody sees |
