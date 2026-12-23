# The Scala juicer's tests, J to W

Every test of the specs from `JuicerBuildSpec` to `WordCountReadingTimeSpec`, with what stands for it here.
`JuicerTestSupport` holds no test.

- **covered**: a test here asserts at least as much about the same case.
- **ported**: it was missing, or covered in part, and the test named now asserts it.
- **changed**: this juicer does something else on purpose. The decision is in section 6 of `plan.md`, and the test named
  asserts the new behaviour.

The file of a test is given without `tests_` and `.sysl`. Paths under `html/` in the Scala tests are without it here, as
`htmlDir` is `""` unless a site sets it (decision 23).

| Verdict | Tests |
|---|---|
| covered | 146 |
| ported | 21 |
| changed | 6 |
| not applicable | 0 |
| all | 173 |

## JuicerBuildSpec

| Scala test | Verdict | Here |
|---|---|---|
| build a minimal site end-to-end | covered | render: "a site is built from its content and layouts" |
| render YAML frontmatter into the page-data shape | covered | render: "front matter is under .page by its own keys, but juicer's keys are juicer's" |
| auto-generate heading IDs from text | covered | markup: "GitHub's ids keep underscores and hyphens and drop other punctuation" |
| render multiple content files into separate pages | covered | render: "each page has a directory of its own, and a section's index is the section's" |
| expand a partial via squiggly | covered | render: "a theme's layouts, partials, shortcodes and static files are used where the site has none", "a partial in a partial sees the page, and the head's metadata is the page's" |
| expand a shortcode via the [= … =] preprocessor | covered | render: "a shortcode is expanded before Markdown, and a deferred one after it, seeing the page and the site" |
| let --baseurl override the site config baseURL | covered | config: "--baseurl replaces the configured URL" |
| expose an `emojify` template builtin | ported | render: "emojify writes the emoji that are named between colons, and leaves other text as it is". The function was missing, and was added with the test |
| expose a `markdownify` template builtin | ported | render: "markdownify writes Markdown as the pages have it" |
| expose relURL and absURL template builtins | covered | host: "relURL and absURL place a path under the base URL", "a URL that names its own scheme or host is left alone" |
| expose site.pages as a list of enriched page records | ported | render: "the site's pages have what is known of each, their HTML and contents included" |
| expose page.permalink, .page.relPermalink, .page.url | covered | render: "a page's addresses are under the base URL" |
| key site.pagesByPath by relPermalink | covered | render: "a page is found by its address, under the base URL's path" |
| skip draft: true pages by default | covered | render: "a draft is left out, and says that it is one where it is asked for" |
| include draft: true pages when --drafts is set | covered | the same |
| emit sitemap.xml with one entry per page | covered | outputs: "the sitemap has every page, by its whole address" |
| render 404.html from the default 404 layout when present | covered | outputs: "the layout 404 makes 404.html, with a page that is not to be indexed" |
| skip 404.html when no 404 layout exists | covered | outputs: "without a layout for it there is no 404.html" |
| expose .page.summary from explicit frontmatter when set | covered | render: "a page's summary is its front matter's, or what is before the mark, or its first words" |
| compute .page.summary from the prefix before `<!--more-->` | covered | the same |
| fall back to first-paragraph plain text capped at 30 words | covered | the same; markup: "a summary has at most thirty words" |
| expose .page.summary on each entry of site.pages | ported | render: "the site's pages have what is known of each, their HTML and contents included" |
| fall back to a theme's layout when the site has none | covered | render: "a theme's layouts, partials, shortcodes and static files are used where the site has none" |
| let the site override theme layouts on a per-file basis | covered | host: "a site's layout wins over its themes', and a theme's over its parent's" |
| fall back to theme partials and shortcodes | covered | render: "a theme's layouts, partials, shortcodes and static files are used where the site has none" |
| ship theme static/ files; site static/ overwrites on path collision | covered | the same |
| chain themes in declared order (earlier wins) | covered | the same |
| copy static/ files into the output tree as-is | covered | render: "a page takes the place of a static file, with a warning, and static files are copied as they are" |

## JuicerdocsThemeSpec

| Scala test | Verdict | Here |
|---|---|---|
| follow the content tree when `nav` is not set | covered | juicerdocs: "the juicerdocs sidebar follows the content tree when nav is not set" |
| arrive with nothing hidden, so it is complete without JavaScript | covered | juicerdocs: "the juicerdocs sidebar arrives with nothing hidden, so it is complete without JavaScript" |
| render `nav` in its own order, with labels, titles and explicit labels | covered | juicerdocs: "the juicerdocs sidebar has nav in its own order, with labels, titles and words of its own" |
| show a `nav` page moved by a permalink without a link rather than with a broken one | changed | T4: it is linked to where it is. juicerdocs: "a nav page moved by a permalink is linked to where it is" |
| resolve `nav` paths of a default language served at the root | covered | juicerdocs: "nav may name a file with its language, also that of a default language at the top of the site" |
| the edit link: be absent unless editURL is set | covered | juicerdocs: "there is no edit link unless editURL is set" |
| name the source file of a page and of a section | covered | juicerdocs: "the edit link names the source file of a page and of a section, whether or not editURL ends in a slash" |
| be replaced or removed by a page's own editURL | covered | juicerdocs: "a page's own editURL replaces the edit link or removes it" |
| show the icon its section names, and the default for none or an unknown one | covered | juicerdocs: "a section's card has the icon it names, and the usual one for none or an unknown one" |
| the page chrome: be translated, the script's words included | covered | juicerdocs: "the words around a juicerdocs page are in its language, the script's included" |

## LayoutOverrideSpec

| Scala test | Verdict | Here |
|---|---|---|
| respect frontmatter layout override on a non-section page | covered | host: "a page's front matter chooses its layout" |
| respect frontmatter layout override on a section index | covered | host: "a section index's front matter chooses its layout" |
| fall back to the default layout when the frontmatter layout is missing | covered | host: "without a layout of its own a page has the one for its kind" |

## LiveReloadSpec

| Scala test | Verdict | Here |
|---|---|---|
| insert the script just before `</body>` | covered | serve: "the script is put just before `</body>`" |
| append at end when `</body>` is absent | covered | serve: "the script is at the end where there is no `</body>`, before the last where there are two, in any case" |
| substitute \_\_VERSION\_\_ with the current build version | covered | serve: "the script has the version of the page" |
| produce idempotent-shaped output if already injected | covered | serve: "a page that has the script already keeps it, and one that is not UTF-8 keeps its bytes" |
| long-poll /\_\_juicer/wait and reload on signal | covered | serve: "the script waits for a change, reloads, tries again after an error, and lets its connection go" |
| include a backoff retry path on network error | covered | the same |
| set cache: 'no-store' on the wait fetch | covered | the same |
| abort the in-flight fetch on pagehide so connection slots free immediately | covered | the same |
| map common SSG extensions correctly | covered | serve: "a file's type goes by its extension, in any case" |
| fall back to octet-stream for unknown / no extension | covered | the same |
| fire for events outside the excluded directory | ported | serve: "a change outside the destination matters" |
| suppress events inside the excluded directory | covered | serve: "a change in the destination does not matter, nor the destination itself or what is made to hold it" |
| suppress an event whose path is exactly the excluded directory | covered | the same |
| not be fooled by a sibling whose name shares a prefix | covered | serve: "a name that only begins as the destination's does is outside it" |
| fire for every event when excludedAbs is null (filter disabled) | ported | serve: "before the destination is known every change matters". The empty path it also tries is not tested: a watched change always has a path under a watched directory |

## NestedPartialSpec

| Scala test | Verdict | Here |
|---|---|---|
| preserve .page access through two levels | covered | host: "a partial in a partial sees the page" |

## OgTagsSpec

| Scala test | Verdict | Here |
|---|---|---|
| emit OG meta tags via `{{ ogTags .page }}` | covered | host: "ogTags writes what the page has, escaped" |
| fall back to summary then site image when frontmatter lacks them | ported | outputs: "ogTags has a page's own words for what its front matter does not give, escaped once"; host: "ogTags prefers the og keys, falls back to the site's image, and leaves out what is missing". `ogImage` was not tested |
| downgrade twitter:card to summary when no image is available | covered | host: "ogTags prefers the og keys, falls back to the site's image, and leaves out what is missing" |

## PageSlugStyleSpec

| Scala test | Verdict | Here |
|---|---|---|
| the site slugStyle: still apply to a page that says nothing | covered | markup: "GitHub's ids keep underscores and hyphens and drop other punctuation"; config: "slugStyle is ignored, with a warning only where it asks for something else" |
| override the site default | covered | markup: the same, and "a page asking for another slugStyle is warned that anchors follow GitHub" |
| override in the other direction too, so a site on github can hold a juicer page | changed | 6: anchors always follow GitHub. render: "anchors follow GitHub, in the page and its contents, whatever slugStyle asks for, with a warning" |
| take a quoted value, since frontmatter strings are written both ways | covered | markup: "a page asking for another slugStyle is warned that anchors follow GitHub" |
| fall back to the site value when the frontmatter is not a string | covered | the same, with "GitHub's ids keep underscores and hyphens and drop other punctuation" |
| leave an unrecognised style on the markdown library's own, not on no ids at all | changed | 6: its anchors are GitHub's too. render: "anchors follow GitHub, in the page and its contents, whatever slugStyle asks for, with a warning" |
| carry the whole github algorithm, not merely the underscore | covered | markup: "GitHub's ids keep underscores and hyphens and drop other punctuation" |
| make a same-page link written for GitHub resolve on that page | covered | markup: "a link written for GitHub finds its heading" |
| not move its neighbours' anchors | changed | 6: every page has GitHub's anchors, so the neighbour's is `the-type_s-own-values`. render: "anchors follow GitHub, in the page and its contents, whatever slugStyle asks for, with a warning" |
| use its own style in the table of contents as well as the body | covered | markup: "a heading's id is the one in the HTML and in the contents", "GitHub's ids keep underscores and hyphens and drop other punctuation" |

## PaginationSpec

| Scala test | Verdict | Here |
|---|---|---|
| slice a section's pages into page/N/index.html runs at the configured paginate size | covered | collect: "a section's list is ten pages at a time, each at page/N/ with the addresses of the others" |
| respect a site-wide `paginate = N` override | covered | collect: "paginate says how many are on a page, a section may say otherwise, and 0 is all of them" |
| expose paginator.first/last anchoring slice 1 and slice N | covered | collect: "a section's list is ten pages at a time, each at page/N/ with the addresses of the others" |
| sortBy = "date" puts newest posts on slice 1 | ported | collect: "sortBy orders a list by date, title or weight, pages with a weight being first, and .section.pages stays" |

## PermalinksSpec

| Scala test | Verdict | Here |
|---|---|---|
| route a post through a [permalinks] :year/:month/:slug pattern | ported | graph: "a section's pages have the addresses of its pattern, and other pages their own" |
| expand :section, :title, :year, :month, :day, :slug tokens together | covered | graph: "a pattern may use every part, and the date is the page's as it was written" |
| leave sections without a [permalinks] entry on the physical path | covered | graph: "a section's pages have the addresses of its pattern, and other pages their own" |
| never permalink the section index (\_index.md) itself | covered | the same |
| respect the htmlDir prefix when writing permalinked output to disk | covered | graph: "htmlDir holds pages with a pattern, and two addresses cannot be the same though their files differ" |

## RelativeLinksSpec

| Scala test | Verdict | Here |
|---|---|---|
| resolve a sibling .md against the source page's directory | covered | graph: "a relative link to a content file is that page's address" |
| climb out of the source directory for a parent-relative .md | covered | the same |
| keep a fragment on the resolved URL | covered | graph: "a link's fragment and query stay" |
| resolve a directory's index file to that section's URL | ported | graph: "folderContent names the file that is a section's index, for its page and for links to it" |
| resolve a non-page file to the path it is published at | covered | bundles: "links and images to files beside pages resolve, from any page and however they are written" |
| leave a site-absolute destination alone | ported | graph: "a link from the top of the site stays as it is where that is the top of its host" |
| leave an external URL alone | covered | graph: "links to other sites, and to other kinds of address, stay as they are" |
| carry the baseURL path into the resolved URL | covered | graph: "under a base URL with a path every link in the site has it" |
| a relative link to a directory: resolve to that section's URL | covered | graph: "a relative link to a directory is that section's address" |
| backlinks: count a relative .md link | covered | graph: "a page has the pages that link to it, by title, each once, and not itself" |

## RelativeSourcePathSpec

| Scala test | Verdict | Here |
|---|---|---|
| exclude vendored themes when --source is a relative path with `..` | covered | source: "a relative source with '..' in it still leaves out the installed themes" |

## RobotsSpec

| Scala test | Verdict | Here |
|---|---|---|
| emit allow-all + Sitemap line by default | covered | outputs: "robots.txt allows everything, and names the sitemap" |
| emit one Disallow: line per entry in site.toml `disallow` | covered | outputs: "robots.txt has a line for each path in disallow, which may be one string" |
| block everything when site.toml sets noindex = true | covered | outputs: "a site that is noindex asks crawlers to leave all of it alone" |
| skip robots.txt when site.toml sets robots = false | covered | outputs: "robots = false leaves robots.txt out" |
| skip pages with frontmatter `noindex: true` | covered | outputs: "a page that is noindex is built, and is not in the sitemap" |

## SearchJsonSpec

| Scala test | Verdict | Here |
|---|---|---|
| emit search.json with one entry per page | covered | outputs: "the search index has every page's title, address, summary and words" |
| strip HTML tags from search.json content | covered | the same |
| escape special JSON characters in search.json | covered | outputs: "the search index reads back as what was written, whatever is in it" |
| skip `<src>/<publicDir>` from the source walk even when -d redirects elsewhere | covered | source: "the output directory, publicDir and .git are never read" |
| create the section directory for nested \_index.md files | covered | graph: "a page's parent and ancestors are the indexes above it, and the home page has none" |

## SectionsSpec

| Scala test | Verdict | Here |
|---|---|---|
| expose .section.pages on a section's \_index page | covered | graph: "a section has its pages, on its index and on each of them, and .page.section is the same"; their addresses in "a section's pages have the addresses of its pattern, and other pages their own" |
| sort .section.pages by frontmatter weight then name | covered | graph: "a section's pages are by weight, then by name on disk, and those without a weight are last" |
| expose .section.subsections listing immediate child sections | covered | graph: "a section has the sections in it, by weight, then by directory" |
| expose .page.parent pointing at the enclosing section's \_index | covered | graph: "a page's parent and ancestors are the indexes above it, and the home page has none" |
| expose .page.ancestors as a chain from root down to parent | covered | the same |
| walk .page.prev / .page.next across section boundaries (DFS reading order) | covered | graph: "previous and next go through a section's index, its pages, then the sections in it" |
| expose isSection on every page record | ported | graph: "a section has its pages, on its index and on each of them, and .page.section is the same" |
| not crash when content files have no headings | covered | render: "without a nav the navigation is every page but the home page, by section" |
| treat `\[=` as a literal start-delimiter (preprocessor escape) | covered | shortcode: "a backslash writes the bracket itself" |
| respect headingShift = 0 (no level shift) | ported | render: "a page's headings are moved by the site's shift, or by its own" |
| respect headingShift = 1 | ported | the same |
| expose .site.root pointing at the root section's \_index | ported | graph: "the whole tree is reached from .site.root, with what is known of each page" |

## SeriesSpec

| Scala test | Verdict | Here |
|---|---|---|
| expose .page.series.name / .pages / .index / .total / .prev / .next | covered | collect: "a page of a series has its place in it, all its pages, and those before and after" |
| sort series pages by seriesOrder, falling back to date for unordered pages | covered | collect: "parts with a seriesOrder are first, then the others by date, and those without one by path" |
| leave .page.series unset on pages without a series frontmatter | covered | collect: "a page of no series has none, one that is not a name is a warning, and elsewhere it is the name" |

## SitedataSpec

| Scala test | Verdict | Here |
|---|---|---|
| expose .site.posts filtered to dated, non-section, non-static pages, newest first | covered | collect: "the posts are the pages that say a date and are neither an index nor static, the newest first" |
| expose .site.authorRegistry as the raw [[authors]] list in declaration order | ported | collect: "everyone in the configuration is in .site.authorRegistry, in its order, and listed though none wrote" |
| expose .site.now with iso/date/long/year keys captured at build time | covered | render: "the time of the build is under .site.now" |
| expose .site.events as the dated event-section pages, sorted ascending — including future dates | covered | collect: "events are the dated pages of their section, the earliest first, those to come among them" |
| still emit detail pages for future-dated events | covered | the same |
| honour eventsSection override | covered | collect: "eventsSection names the section of events" |
| expose .site.calendar as 12 months from current, each with six 7-day weeks | covered | collect: "the calendar is twelve months from this one, over the new year, each six weeks from Sunday" |
| expand a weekly recurring event onto every matching weekday in .site.calendar | ported | collect: "a weekly event is on its day in every week of the calendar's twelve months" |
| aggregate `photos:` frontmatter into .site.photos sorted newest-first | covered | collect: "the photos of every page are together, the newest page's first and each page's in its order" |
| expose .page.slug as the URL stem (last path segment, no slashes) | covered | render: "a page's addresses are under the base URL"; graph: "a section's pages have the addresses of its pattern, and other pages their own" |
| render /authors/index.html when a registry exists, even with no referencing pages | covered | collect: "everyone in the configuration is in .site.authorRegistry, in its order, and listed though none wrote" |
| skip `/authors/<id>/index.html` for authors with no referencing pages | covered | the same |
| default .site.authorsPath to /authors/ when site.toml doesn't set it | ported | collect: "authorsPath moves the authors' pages, with its slashes or without, and is /authors/ when not set" |
| honour site.toml authorsPath = "/team/" — emit team listing + per-author at /team/ | ported | the same |
| accept forgiving authorsPath shapes (team, /team, team/, /team/) and normalize | covered | the same |
| expose .site.pagesByYear grouping the same posts list by year, year descending | covered | collect: "the posts are under .site.pagesByYear too, which a page may show by the layout it names" |

## SlugSpec

`slugify` is squiggly's, and squiggly's own suite has every case of this spec, so they are not repeated here.

| Scala test | Verdict | Where |
|---|---|---|
| lowercase ASCII alphanumerics and dash-separate non-alnum runs | covered | squiggly's `tests_slugs.sysl`: "slugify keeps Latin slugs as they were" |
| fold common Latin diacritics to ASCII | covered | the same |
| collapse runs of symbols and trim leading/trailing dashes | covered | the same |
| keep ASCII digits | covered | the same |

## SlugStyleSpec

| Scala test | Verdict | Here |
|---|---|---|
| the default slug style: collapse an underscore to a hyphen, as it always has | changed | 6: it stays. markup: "GitHub's ids keep underscores and hyphens and drop other punctuation" |
| keep an underscore, which is the whole reason it exists | covered | markup: "GitHub's ids keep underscores and hyphens and drop other punctuation" |
| drop punctuation without leaving a hyphen behind | covered | the same |
| drop a dot rather than turn it into a separator | covered | the same |
| lowercase, and turn a space into a hyphen | covered | the same |
| keep a hyphen the author wrote | covered | the same |
| make a same-page link written for GitHub resolve here too | covered | markup: "a link written for GitHub finds its heading" |
| leave an unrecognised style on the default rather than dropping ids | changed | 6: its anchors are GitHub's. render: "anchors follow GitHub, in the page and its contents, whatever slugStyle asks for, with a warning" |
| match GitHub's non-collapsing behaviour on a double space | covered | markup: "GitHub's ids keep underscores and hyphens and drop other punctuation" |
| answer an empty string for a heading that is entirely punctuation | covered | the same |

## SubpathLinksSpec

| Scala test | Verdict | Here |
|---|---|---|
| prefix paragraph links with baseURL.path | ported | graph: "under a base URL with a path every link in the site has it" |
| prefix list-item links with baseURL.path | covered | graph: "a link is resolved wherever in the page it is, and in its summary"; markup: "every kind of link and image is rewritten, wherever it is" |
| prefix nested list-item links | covered | the same |
| prefix blockquote links | covered | the same |
| prefix links inside a markdownify'd template string | covered | graph: "a link in a template's Markdown is from the top of the site, under the base URL's path" |
| leave a same-page anchor alone | covered | graph: "under a base URL with a path every link in the site has it" |
| leave a same-page anchor alone in a markdownify'd template string | covered | graph: "a link in a template's Markdown is from the top of the site, under the base URL's path" |
| leave absolute http(s) URLs alone | covered | graph: "links to other sites, and to other kinds of address, stay as they are" |

## TaxonomiesSpec

| Scala test | Verdict | Here |
|---|---|---|
| emit a `/tags/<slug>/` archive page per tag | covered | collect: "each tag has a page of its pages, the newest first, and one tag may be a string" |
| emit a /tags/index.html listing every tag with a count | covered | collect: "the list of tags has the most used first, and those used as much by name" |
| treat categories as a separate axis from tags without collision | covered | collect: "categories are apart from tags" |
| skip tag/category archives when no matching layout is provided | covered | collect: "without a layout there are no pages of tags, and .site.tags is there all the same" |
| expose .site.tags inside any rendered page even without archive layouts | covered | the same |

## ThemeAddSpec

| Scala test | Verdict | Here |
|---|---|---|
| derive a theme name from a typical HTTPS git URL | covered | themes: "a theme's name comes from the URL, or from the subdirectory" |
| derive a name from an SSH-style git URL | covered | the same |
| leave a name without .git suffix alone | covered | the same |

## ThemeInheritanceSpec

| Scala test | Verdict | Here |
|---|---|---|
| resolve a partial that lives only in an inherited theme | covered | source: "a partial that only an inherited theme has is found" |
| let the inheriting theme override a partial from its parent | covered | source: "a theme's partial wins over its parent's, and the site's over both" |
| let site files override a partial from any theme in the chain | covered | the same |
| resolve transitively through a chain A -> B -> C | covered | source: "inheritance is followed all the way down" |
| combine a site-level overlay with a theme's own inheritance | covered | source: "a theme listed before another wins over it and what it inherits" |
| fail with a traced error when the inheritance graph has a cycle | covered | source: "a cycle is reported with the way round it" |
| resolve a diamond once, keeping the first occurrence | covered | source: "a theme reached twice is kept once, where it came first" |
| fail with a clear error when an inherited theme does not exist | covered | source: "inheriting a theme that is not there is an error" |
| build unchanged when a theme ships no theme.toml | covered | source: "a theme without a theme.toml stands alone" |

## WordCountReadingTimeSpec

| Scala test | Verdict | Here |
|---|---|---|
| expose .page.wordCount and .page.readingTime from rendered prose | covered | render: "words are counted, and the time they take is rounded up" |
| round .page.readingTime up and floor at 1 for non-empty pages | covered | the same |
| fall back to filesystem mtime for .page.date when frontmatter has none | ported | render: "a page without a date has its file's, and one that is no date is a warning" |
