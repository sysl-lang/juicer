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
| YAML front matter and data files; drafts | `Process.scala`, `package.scala` | yaml 0.1.6, toml 0.1.6 |
| Markdown | `package.scala` (`buildMarkdownConfig`) | markdown 0.5.4, except attributes (gap 4) |
| Emoji shortcodes | markdown's `EmojiConfig` | markdown 0.5.4 `emoji()` |
| Heading shift, unique ids, table of contents, link rewriting | `BuildSupport.scala`, `package.scala` | markdown's `Doc` (`walk`, `set_kind`), `heading_ids()`, new |
| Highlighting from site and theme grammars, with language aliases | `package.scala` (`loadHighlighters`) | highlighter 0.3.1, new alias table |
| Templates, layouts, partials | squiggly | squiggly 0.2.0 |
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
| Image variants, cached by content hash | `ImageVariants.scala`, `ImageVariantGenerator.scala` | stb 0.2.3 (decode, resize, JPEG, PNG), libwebp 0.1.4; AVIF is gap 3 |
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
| 1 | httpd cannot be imported, and its routes are fixed | A program that names it as a dependency fails: `'httpd' has no modules — a package is a tree of directories holding source, each of them a module, and there is nothing here to import`. `serve` takes an address and a `Config`, with no request handler | httpd | S6 |
| 2 | A recursive watch is not recursive on Linux | Documented in libuv's README: `FS_EVENT_RECURSIVE` "is not honoured there and each subdirectory needs a watcher of its own". Not run on Linux. `sysl.fs.watch` is non-recursive by design | libuv | live reload on Linux |
| 3 | No AVIF | stb's `decode` answers `unknown image type` for an AVIF file, libwebp handles WebP only, and there is no AVIF package | a new binding | the `avif` image format |
| 4 | No attribute syntax in markdown | `## Hello {#own .big}` renders as `<h2 id="hello-own-big">Hello {#own .big}</h2>`, and `{width=30}` after an image stays as text | markdown | nothing (decision 1) |
| 5 | squiggly 0.1.5 does not build with json 0.5.0 | `enum 'Json' has no variant 'Real'` at `convert.sysl:53`. It builds with json 0.2.6 | squiggly | nothing: fixed in squiggly 0.2.0, which juicer uses |
| 6 | No Linux x86-64 build of sysl | The 0.23.0 release has `darwin-arm64` and `linux-arm64` archives only, and the docs workflows run on `ubuntu-latest`, which is x86-64 | sysl | cut-over in CI |
| 7 | A parsed TOML or YAML value does not say where it was | `title = 3` parses to `Entry(key: "title", value: Int(3))`, with no position, so a value of the wrong type is reported as `site.toml: 'title' must be a string`, without a line | toml, yaml | the line number in those messages |
| 8 | YAML numbers lose the text they were written as | `version: 1.10` reads as `1.1` and the key `007` as `7`. The Scala juicer keeps `1.10` | yaml | front matter and data holding unquoted version numbers |
| 9 | A key given twice in a YAML mapping is accepted | `a: 1`, `a: 2` parses to a map with both entries; YAML 1.2 requires keys to be unique. juicer keeps the last | yaml | nothing |

What httpd owes: an importable module; a handler that receives the request (method, path, query) and
answers a status, headers and body; a handler that may wait, for the long-poll; and an "address in
use" error the caller can tell apart, so `serve` can try the next port.

Areas looked at and found not to be gaps:

- **Time zones.** juicer computes everything in UTC, and `sysl.time` covers that.
- **Localized dates.** Month and weekday names are English in `sysl.time` and squiggly. They are
  English in the Scala juicer's own dates too, so nothing is lost.
- **Runaway grammars.** The Scala juicer stops a highlighter after five seconds. Oniguruma's binding
  has a retry limit instead, so no thread is needed.
- **Built-in files.** sysl's `embed_dir` reads a directory at compile time.

## 3. Markdown differences

### Method

The Scala side is the installed juicer 0.4.8 building each site's `content/` with a layout that
prints only `{{ .content }}`, GitHub slugs and no heading shift. The sysl side is markdown 0.5.4 with
footnotes, tables, strikethrough, autolinks, task lists, emoji, math, alerts, smart punctuation,
definition lists and heading ids. The comparison ignores spacing around block tags, `<br />` against
`<br>`, quote entities, and the values of `href` and `src`. **Link destinations are therefore not
compared**, and neither is highlighted code, since no grammars were loaded. Pages with shortcodes are
skipped, because the sysl side has no shortcode pass yet.

| Docs | Pages | State |
|---|---|---|
| texish (the Scala version's docs; the rewrite has no docs site) | 38 | compared: 22 the same, 16 different in 47 places |
| sysl | 179 | **pending** |
| juicer | 87, of which 34 use `[= =]` shortcodes | **pending** |
| fettle | 16 | **pending** |

### Results so far

42 of the 47 differences in the texish docs were read. Those whose cause was visible in the
comparison's excerpts are of three kinds. In each, a minimal case was given to cmark or cmark-gfm,
which agrees with sysl. The remaining differences have not been classified.

| Difference | Scala | sysl | Action |
|---|---|---|---|
| `\|` in a code span in a table cell | keeps the backslash | `\|` becomes a pipe, as cmark-gfm does | none; sysl is right |
| A quote straight after a code span or link (`` `box`'s ``) | an opening quote, `‘s` | an apostrophe, `’s` | none; sysl is right |
| Unbalanced backticks (`` `` `` `` ``) | later code spans pair up | they do not, as in cmark | fix the source: that page needs a longer fence |

Differences known from the sources and probes, which the texish docs do not show:

| Difference | Effect |
|---|---|
| Alerts: `callout callout-note` with inner `div`s becomes `markdown-alert markdown-alert-note` with a `<p class="markdown-alert-title">` | CSS in juicerdocs, juicerapi and juicerstudy |
| The Scala default slug joins words differently from GitHub's | anchors move on pages not already using `slugStyle = "github"` |
| Attributes `{#id .class}` are not read | a search for `{#name` and `{.name` in the four docs trees found no use as an attribute |
| libyaml refuses a plain value that starts with a backtick | three sysl reference pages (`ffi`, `attributes`, `vectors`) have such a `summary:`; quote it in the sysl repository |

Reported from other work and **not reproduced here**:

- The Scala juicer ends a definition-list item at its first line break. sysl markdown has a test for
  lazy continuation there, so the port needs a test that juicer turns `definition_lists()` on.
- Long inline code in table cells overflows in juicerdocs. The Scala repository's `theme-polish`
  branch is meant to fix it, so the themes are copied after that branch lands.

### Finishing the comparison

`$WORK` holds `<site>/` (the content, `site.toml`, layouts, and for juicer its shortcodes), `mdprobe`
(a small program that renders a tree with the options above) and `cmp.py` (the comparison). For each
of `sysl`, `juicer` and `fettle`:

```
juicer build -s $WORK/<site> -d $WORK/out-<site>
$WORK/p1/mdprobe $WORK/<site>/content $WORK/new-<site>
python3 $WORK/cmp.py $WORK <site> 40
```

The last argument is how many kinds of difference to print. `$WORK/<site>/site.toml` is:

```toml
title="t"
baseURL="http://x.test/"
slugStyle="github"
headingShift=0
htmlDir=""
feeds=false
themeDir="none"
stripPrefix=false
```

`layouts/_default/` needs `file.html`, `folder.html` and one file for each `layout:` named in the
front matter, all holding `{{ .content }}`.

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
    graph.sysl            sections, cascade, permalinks, languages
    collect.sysl          taxonomies, authors, series, archives, events, photos
    render.sysl           pages, archives, bundle assets
    outputs.sysl          feeds, sitemap, robots, search, aliases, 404
    assets.sysl           Sass, esbuild, fingerprints
    images.sysl           dimensions and variants
    serve.sysl            server, watcher, live reload
    themes.sysl           theme add and upgrade
themes/                   the official themes, decision 5
```

| Type | Holds |
|---|---|
| `Config` | the settings that place and name things, typed; the source root, absolute |
| `Settings` | every key with the file that set it, asked by type: `text`, `truth`, `number`, `names` |
| `Site` | the manifest: pages, bundle assets, templates by kind, static files, data, the theme chain, warnings |
| `Page` | path, cleaned section and name, front matter, Markdown body and the line it begins on. Later stages add language, parsed `Doc`, contents, URL, rendered HTML, summary |
| `Section` | its index page, child pages and child sections |
| `Graph` | sections, page order, links between pages, translations |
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

Themes are copied after `theme-polish` lands. The alert CSS is then changed, with before and after
screenshots of the same pages in light and dark.

Build the sysl, texish and fettle docs with the released Scala juicer and with this one, from the
same sources, and compare the two output trees:

1. The same set of files, by path.
2. HTML compared after the normalization in section 3, **with link destinations included**.
3. `sitemap.xml`, `robots.txt`, `search.json` and feeds compared as data, ignoring build times.
4. Every internal link and anchor in the new tree resolves.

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
