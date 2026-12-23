# The Scala juicer's tests

Every test of the Scala juicer's 48 specs, at its commit 464dbd7, with what stands for it here. `JuicerTestSupport` holds none.

- **covered**: a test here asserts at least as much about the same case.
- **ported**: it was missing, or covered in part, and the test named now asserts it.
- **changed**: this juicer does something else on purpose. The decision is in section 6 of `plan.md`, and the test named
  asserts the new behaviour.
- **not applicable**: it tests something that this juicer does not have.

The file of a test is given without `tests_` and `.sysl`; "the same" is what the row above it names. Paths under `html/` in
the Scala tests are without it here, as `htmlDir` is `""` unless a site sets it (decision 23).

| Verdict | Tests |
|---|---|
| covered | 270 |
| ported | 40 |
| changed | 14 |
| not applicable | 2 |
| all | 326 |

## AliasesSpec

| Scala test | Verdict | Here |
|---|---|---|
| emit a meta-refresh redirect at each listed alias | covered | outputs: a page has a redirect at each of its aliases |
| accept a single-string alias as well as a list | covered | outputs: one alias may be written as a string, and none as nothing |
| use the alias.html layout when one is provided | covered | outputs: the layout alias lays redirects out, with the page they lead to |
| emit no alias pages for a page that doesn't declare aliases | covered | outputs: one alias may be written as a string, and none as nothing; render: each page has a directory of its own … |

## AssetPipelineSpec

| Scala test | Verdict | Here |
|---|---|---|
| return Disabled when [assets] is missing | covered | assets: a site with no [assets], or with it turned off, builds none … |
| return Disabled when [assets] enabled is false | covered | the same |
| parse a single inline sass entry | ported | assets: a style sheet goes through sass … now also where `minify` is not given |
| parse a list of esbuild entries with minify and custom logical name | covered | assets: an asset is one table or one of an array …; a style sheet goes through sass … |
| ignore entries missing input or output | changed | M7. assets: a mistake in [assets] is reported at the line that holds it |
| be a no-op when config is disabled | covered | assets: a site with no [assets], or with it turned off, builds none … |
| compile sass through the backend and put the URL in the manifest | covered | assets: a style sheet goes through sass …; media: a build writes its assets once each … |
| fingerprint the output filename and produce a stable hash for stable bytes | covered | assets: two builds give the same names, wherever the site is … |
| register a sass entry's URL … without writing the file when the backend is unavailable | covered | assets: without sass the URL is still answered, nothing is made … |
| fall back to a verbatim copy for esbuild entries when the backend is unavailable | covered | assets: without esbuild a script is copied as it is … |
| skip an entry whose source is missing | changed | M7. assets: a file that is in neither the site nor its themes is an error |
| support a CopyEntry that just copies bytes | covered | assets: a copied file is copied byte for byte and needs neither program |
| return the input string unchanged when no [assets] block is configured | ported | media: a build writes its assets once each … now also once `[assets]` is gone |
| register the configured sass output URL … regardless of whether sass is available | covered | assets: without sass the URL is still answered …; asset answers the URL of what was built … |
| fingerprint the URL when [assets] fingerprint = true | covered | media: a build writes its assets once each, with the hash that the template is told … |

## AuthorsSpec

| Scala test | Verdict | Here |
|---|---|---|
| resolve frontmatter `author: <id>` to the [[authors]] registry entry | covered | collect: a page's author is who the configuration says |
| support multi-author posts via authors: [a, b] | covered | the same |
| emit `/authors/<id>/` archive pages when author-page layout is provided | covered | collect: an author has a page of theirs, the newest first … |
| emit /authors/index.html when author-list layout is provided | covered | the same |
| expose .site.authors filtered to authors with pages | covered | the same |

## BacklinksSpec

| Scala test | Verdict | Here |
|---|---|---|
| list every page that links to the current page | covered | graph: a page has the pages that link to it, by title, each once, and not itself |
| be empty when no pages link in | ported | graph: an address with a fragment or a query links to its page, and a page that nothing links to has an empty list |
| skip self-links | covered | graph: a page has the pages that link to it …; and the test above, by its address |
| ignore absolute URLs and fragment-only anchors | covered | graph: a page has the pages that link to it … |
| strip fragment and query from link destinations before matching | ported | graph: an address with a fragment or a query links to its page … |
| collect links inside lists and tables | covered | graph: a page has the pages that link to it … |
| expose backlinks in section _index records too | covered | the same |

## BuildVersionSpec

| Scala test | Verdict | Here |
|---|---|---|
| carry the build's semantic version | covered | command: the version is the package's, a semantic version, and the banner holds no other |
| name the tool and the build's version, and nothing else | covered | the same |
| not carry a version literal of its own | covered | the same |

## BundlesSpec

| Scala test | Verdict | Here |
|---|---|---|
| copy non-markdown siblings of a section to its outdir | covered | bundles: the files beside a section's pages are at its address …; under a base URL with a path … |
| expose .page.assets in the order they appear on disk (filename asc) | covered | bundles: the files beside a section's pages are at its address … |
| expose the parent section's assets to leaf pages in the same bundle | covered | the same |
| expose .section.assets matching .page.assets for the enclosing section | covered | the same |
| NOT copy assets from a directory that has no markdown files | covered | bundles: data, templates, hidden files, and files in a directory with no page are not published |
| NOT treat YAML / TOML / HTML files as bundle assets | covered | the same |
| not leak ancestor-bundle assets into a sub-bundle | covered | bundles: a section has its own files and not those of the sections above and below it |
| give root content its assets at the dst root, no html prefix | covered | the same; bundles: under a base URL with a path … |
| resolve bare imageVariants paths against the page's bundle dir | covered | media: the test of that name |
| resolve bare imageDims paths against the page's bundle dir | covered | media: the test of that name |
| expose an empty .page.assets when the section has no bundle assets | covered | bundles: a section with no files has an empty list … |

## CascadeSpec

| Scala test | Verdict | Here |
|---|---|---|
| apply root _index cascade to every descendant page | covered | graph: an index passes front matter down to every page under it, and nothing to itself |
| apply nested-section cascade only to descendants of that section | covered | graph: a nearer section's value wins … |
| let a page's own frontmatter override a cascaded value | covered | the same |
| let a nearer ancestor's cascade override a farther ancestor's | covered | the same |
| NOT apply a section's own cascade to its own _index.md | covered | graph: an index passes front matter down …; a nearer section's value wins … |
| leave the rendered frontmatter unchanged when no cascade is declared anywhere | ported | graph: an index passes front matter down … now also once the cascade is gone |

## CommentsSlotSpec

| Scala test | Verdict | Here |
|---|---|---|
| expose [comments] config to templates | ported | render: a settings table such as [comments] is under .site, now with a second key, in capitals and small letters |
| be absent when no [comments] section is configured | covered | the same |

## DataFilesSpec

| Scala test | Verdict | Here |
|---|---|---|
| expose a single top-level TOML data file | covered | source: a TOML data file is at its name; numbers: a number in a data file prints as it was written … |
| load YAML data files alongside TOML | covered | source: YAML data files are read beside TOML ones |
| namespace nested directories under .site.data | covered | source: directories under the data directory nest |
| let a site key override a theme's same-named data file | covered | source: the site's data file replaces a theme's of the same name, whole |

## DateArchivesSpec

| Scala test | Verdict | Here |
|---|---|---|
| emit `/<year>/` archive pages when dateArchives = true | covered | collect: dateArchives makes a page for each year and month … |
| emit `/<year>/<month>/` archive pages when date-month layout is present | covered | the same |
| skip date archives entirely when dateArchives is unset / false | ported | collect: there are no pages of years unless dateArchives asks … now with both layouts, unset and false |
| exclude pages without explicit date frontmatter from date archives | covered | collect: dateArchives makes a page for each year and month … |

## DatesSpec

| Scala test | Verdict | Here |
|---|---|---|
| parse a full ISO-8601 .page.date and expose format helpers | ported | render: a page's date is given in each form … now also with `Z` |
| parse a plain YYYY-MM-DD .page.date as midnight UTC | covered | the same |

## DeferredShortcodeSpec

| Scala test | Verdict | Here |
|---|---|---|
| expand with access to .page.title from the enclosing file | covered | render: a shortcode is expanded before Markdown, and a deferred one after it … |
| list section children via .page.pages on a section _index | covered | shortcode: a deferred shortcode can list the pages of its section; graph: an index's record has its pages and sections wherever it is met … |
| expose .site.title from a deferred shortcode | covered | render: a shortcode is expanded before Markdown, and a deferred one after it … |
| be a no-op when no [~ marker appears in the rendered content | covered | the same; shortcode: html with no deferred shortcodes is unchanged |
| the classic preprocessor should still work unchanged | covered | render: a shortcode is expanded before Markdown, and a deferred one after it … |

## DuplicateHeadingIdSpec

| Scala test | Verdict | Here |
|---|---|---|
| get a numeric suffix rather than a duplicate id | covered | markup: a repeated heading's id is numbered |
| keep counting past the second | covered | the same |
| not disturb a document whose headings are all distinct | covered | markup: headings that differ have the ids of their words |
| leave no duplicate id anywhere in the page | covered | markup: a repeated heading's id is numbered |
| skip a suffix that a real heading has already taken | covered | markup: a number another heading already has is passed over |
| dedupe an explicit id, which shares the same namespace | changed | D1. markup: a slug is numbered past an own id anywhere in the page …; the heading that says its id keeps it, and the other is numbered |
| resolve a type and its constructor separately under the github style | covered | markup: ids that differ only in case are one id |
| carry the suffix into the page TOC, not just the HTML | covered | markup: a heading's id is the one in the HTML and in the contents |

## ExcludeDirsSpec

| Scala test | Verdict | Here |
|---|---|---|
| skip a named top-level subdirectory during the site walk | covered | source: excludeDirs leaves out a directory at the top |
| accept a single string as well as an array | covered | source: excludeDirs may be one string |
| skip a nested path (multi-segment exclude) | covered | source: excludeDirs leaves out a nested directory and not its parent |
| tolerate entries that point at nonexistent directories | covered | source: excludeDirs may name directories that are not there |

## FeedsSpec

| Scala test | Verdict | Here |
|---|---|---|
| emit a site-wide feed.xml at the root | covered | outputs: the site's feed has its pages, the newest first … |
| emit per-section feed.xml inside each section directory | covered | outputs: each section that has pages has a feed …; with htmlDir a section's feed is beside the section's page … |
| skip per-section feed for sections with no non-_index pages | covered | outputs: each section that has pages has a feed … |
| emit a `<link rel="enclosure">` per entry when a page declares audio: frontmatter | covered | outputs: a page's audio is an enclosure of its entry … |
| respect feeds = false to disable feed emission | covered | outputs: feeds = false leaves every feed out |

## FuturePostsSpec

| Scala test | Verdict | Here |
|---|---|---|
| skip future-dated posts by default | ported | render: a page dated in the future is left out … now also of `.section.pages` |
| include future-dated posts when --future is passed | covered | the same; command: build takes its options in any order |
| never skip pages relying on mtime-fallback for .page.date | covered | the same: its home page has no date, and its file is newer than the time of the build |

## GlobalRootScopeSpec

| Scala test | Verdict | Here |
|---|---|---|
| be reachable as $.site.authorsPath inside a for-loop body | covered | collect: inside a loop .site.authorsPath is reached from the root … |
| fail because `.` is the loop element, not the page | covered | the same |
| also be reachable via $.site.authorsPath inside a for-loop | covered | the same |

## HeadingShiftSpec

| Scala test | Verdict | Here |
|---|---|---|
| still apply to a page that says nothing | covered | render: a page's headings are moved by the site's shift, or by its own |
| override the site value | covered | the same |
| override upward as well as downward | covered | the same |
| take a quoted value, since a frontmatter number may arrive as a string | covered | the same |
| fall back to the site value when the frontmatter is not a number | covered | the same |
| shift only the page that asked, not its neighbours | covered | render: a page's shift is its own alone |

## HighlighterSpec

| Scala test | Verdict | Here |
|---|---|---|
| highlight fenced code blocks when `grammars/<lang>.tmLanguage.json` is present | covered | markup: code is highlighted by a grammar the site has |
| leave plain `<pre><code>` alone when the language has no grammar | covered | markup: code in a language without a grammar is plain and escaped. Python, which the Scala test uses, has a grammar now (18) |
| skip highlighting entirely when no grammars/ directory exists | changed | 18. markup: a site without grammars has juicer's … |
| skip a malformed grammar without failing the whole build | covered | markup: a grammar that is not JSON is a warning at its line, and the others are used |
| colour a string's quotes as the string, not as punctuation | covered | markup: a string's quotes are coloured as the string |
| read \w as Unicode, so an accented identifier is one token | covered | markup: an accented word is one word to a grammar |

## I18nSpec

| Scala test | Verdict | Here |
|---|---|---|
| expose .page.lang derived from `content/<lang>/` when languages is set | covered | languages: a page's language is the directory it is in, and its address has it |
| leave .page.lang empty for single-language sites | covered | languages: a site with one language has none on its pages … |
| expose .page.translations linking same-stem pages across languages | covered | languages: a page's translations are the pages at its place in the other languages; a page and a section of one name are not translations … |
| resolve i18n strings via the i18n template helper | covered | host: a word is the language's, then the default language's, then its own key; languages: i18n, relLangURL and absLangURL go by the page's language … |
| fall back to the literal key when no translation exists | ported | languages: a site with one language has the words of the default language, though its pages have none |
| publish the default language at the root under defaultLanguageInRoot | covered | languages: the default language is at the top of the site …; under htmlDir a language's pages are in it … |
| give default-language translation links no prefix under defaultLanguageInRoot | covered | languages: a page's translations …; a page and a section of one name are not translations … |
| emit hreflang alternates in the sitemap for multilingual pages | covered | languages: the sitemap has each page's translations beside it … |
| leave the sitemap free of hreflang for single-language sites | covered | languages: the sitemap of a site with one language has no translations in it |
| load i18n dictionaries shipped by the active theme, site overriding | covered | host: a site's words are over its themes', key by key |
| let an earlier theme in the chain override an inherited theme's i18n | covered | the same |
| scope .site.root to the page's language for multilingual navigation | covered | languages: .site has the pages, the root and the navigation of the page's language |
| write per-section feeds at the prefix-free path under defaultLanguageInRoot | covered | languages: each language has feeds of its own pages … |
| prefix a site-relative path with the language segment via relLangURL | covered | languages: i18n, relLangURL and absLangURL go by the page's language … |
| render theme chrome via the default-language fallback on a single-language site | ported | languages: a site with one language has the words of the default language … |
| expose .page.languages with a switch URL and current flag for every language | covered | languages: a page can be changed to every language … |
| keep prev/next navigation within a single language | covered | languages: previous, next, parent and ancestors stay within a language; graph: previous and next go through a section's index … |

## ImageDimensionsSpec

| Scala test | Verdict | Here |
|---|---|---|
| read a PNG header | covered | images: an image's size is in its header, whatever follows |
| read a GIF89a header | covered | the same |
| read a baseline JPEG SOF0 header | ported | the same, now also with an empty segment first and one component |
| read a WebP VP8X header | covered | the same |
| return None for an unrecognized blob | covered | images: bytes that begin like no image are not one |
| return None for an empty / too-short blob | covered | the same |

## ImageDimsBuiltinSpec

| Scala test | Verdict | Here |
|---|---|---|
| read dimensions of a static-shipped image | covered | images: imageDims answers a map, which is empty where there is no size |
| return an empty map when the image is missing | covered | the same |

## ImageVariantGeneratorSpec

| Scala test | Verdict | Here |
|---|---|---|
| return passthrough only when feature is disabled | covered | images: without [images] an image has its size and no copies |
| return passthrough only when the backend is Unavailable | not applicable | The encoders are part of juicer, and cannot be missing as ImageMagick can |
| return passthrough only when the source is missing | ported | images: srcset lists the copies of one format, now also what a missing image has |
| generate variants in (format, width) order with the stub backend | covered | images: copies are made in the order of the formats and then of width, none wider than the image |
| memoise per build — second call returns the same VariantSet | ported | images: an image that many pages ask for is worked on once in a build |
| build a comma-separated url + w descriptor list | ported | images: srcset lists the copies of one format, now each of the three |
| return empty when the requested format isn't configured | covered | the same |

## ImageVariantsSpec

| Scala test | Verdict | Here |
|---|---|---|
| return Disabled when [images] is absent | covered | images: copies are made only where [images] says enabled |
| return Disabled when [images] enabled = false | covered | the same |
| use DefaultEnabled values when only enabled = true is set | covered | the same |
| honour widths, formats, quality, and cacheDir overrides | covered | images: [images] sets the widths, formats, quality and directory |
| clamp quality to 1..100 and drop bogus widths | changed | M7. images: a setting that makes no sense is an error at its line. A width given twice still counts once |
| drop unknown format names silently | changed | M7. images: a setting that makes no sense is an error at its line |
| be deterministic and 16 hex chars | covered | images: the name of the hash and its values are the usual ones |
| differ for different inputs | covered | the same |
| produce the FNV-1a 64 reference value for the empty input | covered | the same |
| follow the `<stem>-<width>w.<hash>.<ext>` scheme | covered | colours: a copy's name has the image, the format, the quality and the version of how it is made |
| use the source ext for `original` | changed | M17. images: a copy in the original's format has that format's extension, however the original's is written |
| map known formats to canonical extensions | ported | images: a copy has the type and extension of its format, and one in the original's those of the original |
| type known sources for `original` | ported | the same |
| return empty for unrecognised source extensions | not applicable | A file of an unknown format has no copies, and so none without a type. images: a file that juicer does not know the format of is used as it is |
| look up MIME for named formats | ported | images: a copy has the type and extension of its format … |

## ImageVariantsBuiltinSpec

| Scala test | Verdict | Here |
|---|---|---|
| emit a passthrough-only set when [images] is absent | ported | media: a template is given every copy of an image with its width, format and type, and each is published |
| generate webp + original variants when [images] enabled = true | ported | the same |
| build a comma-separated url + width descriptor list | covered | images: srcset lists the copies of one format; media: a build keeps the copies it made, and makes them once |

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
| sortBy = "date" puts newest posts on slice 1 | ported | collect: "sortBy orders a list by date, title or weight, pages with a weight being first, and .section.pages with it" |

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
| fall back to filesystem mtime for .page.date when frontmatter has none | changed | Y1. render: "a page without a date has none in any form …"; graph: "in a pattern a page without a date has its file's …" |
