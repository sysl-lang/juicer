# The Scala juicer's tests, A to I

Every test of the 25 specs from `AliasesSpec` to `ImageVariantsSpec`, and what stands for it here. The files named are in
`sh/sysl/juicer/`, without `tests_` and `.sysl`; a decision is a row of section 6 of `plan.md`.

- **covered**: a test here asserts at least as much about the same case.
- **ported**: it was missing, or covered in part, and was written or added to the test named.
- **changed**: juicer does something else on purpose, by the decision named, and the test named asserts it.
- **not applicable**: it tests something that juicer does not have.
- **finding**: juicer does something else, and no decision says so.

| Spec | Test | Verdict | Where, or why |
|---|---|---|---|
| Aliases | emit a meta-refresh redirect at each listed alias | covered | outputs: a page has a redirect at each of its aliases |
| Aliases | accept a single-string alias as well as a list | covered | outputs: one alias may be written as a string, and none as nothing |
| Aliases | use the alias.html layout when one is provided | covered | outputs: the layout alias lays redirects out, with the page they lead to |
| Aliases | emit no alias pages for a page that doesn't declare aliases | covered | outputs: one alias may be written as a string, and none as nothing; render: each page has a directory of its own … |
| AssetPipeline | return Disabled when [assets] is missing | covered | assets: a site with no [assets], or with it turned off, builds none … |
| AssetPipeline | return Disabled when [assets] enabled is false | covered | the same |
| AssetPipeline | parse a single inline sass entry | ported | assets: a style sheet goes through sass … now also where `minify` is not given |
| AssetPipeline | parse a list of esbuild entries with minify and custom logical name | covered | assets: an asset is one table or one of an array …; a style sheet goes through sass … |
| AssetPipeline | ignore entries missing input or output | changed | M7. assets: a mistake in [assets] is reported at the line that holds it |
| AssetPipeline | be a no-op when config is disabled | covered | assets: a site with no [assets], or with it turned off, builds none … |
| AssetPipeline | compile sass through the backend and put the URL in the manifest | covered | assets: a style sheet goes through sass …; media: a build writes its assets once each … |
| AssetPipeline | fingerprint the output filename and produce a stable hash for stable bytes | covered | assets: two builds give the same names, wherever the site is … |
| AssetPipeline | register a sass entry's URL … without writing the file when the backend is unavailable | covered | assets: without sass the URL is still answered, nothing is made … |
| AssetPipeline | fall back to a verbatim copy for esbuild entries when the backend is unavailable | covered | assets: without esbuild a script is copied as it is … |
| AssetPipeline | skip an entry whose source is missing | changed | M7. assets: a file that is in neither the site nor its themes is an error |
| AssetPipeline | support a CopyEntry that just copies bytes | covered | assets: a copied file is copied byte for byte and needs neither program |
| AssetPipeline | return the input string unchanged when no [assets] block is configured | ported | media: a build writes its assets once each … now also once `[assets]` is gone |
| AssetPipeline | register the configured sass output URL … regardless of whether sass is available | covered | assets: without sass the URL is still answered …; asset answers the URL of what was built … |
| AssetPipeline | fingerprint the URL when [assets] fingerprint = true | covered | media: a build writes its assets once each, with the hash that the template is told … |
| Authors | resolve frontmatter `author: <id>` to the [[authors]] registry entry | covered | collect: a page's author is who the configuration says |
| Authors | support multi-author posts via authors: [a, b] | covered | the same |
| Authors | emit `/authors/<id>/` archive pages when author-page layout is provided | covered | collect: an author has a page of theirs, the newest first … |
| Authors | emit /authors/index.html when author-list layout is provided | covered | the same |
| Authors | expose .site.authors filtered to authors with pages | covered | the same |
| Backlinks | list every page that links to the current page | covered | graph: a page has the pages that link to it, by title, each once, and not itself |
| Backlinks | be empty when no pages link in | ported | graph: an address with a fragment or a query links to its page, and a page that nothing links to has an empty list |
| Backlinks | skip self-links | covered | graph: a page has the pages that link to it …; and the test above, by its address |
| Backlinks | ignore absolute URLs and fragment-only anchors | covered | graph: a page has the pages that link to it … |
| Backlinks | strip fragment and query from link destinations before matching | ported | graph: an address with a fragment or a query links to its page … |
| Backlinks | collect links inside lists and tables | covered | graph: a page has the pages that link to it … |
| Backlinks | expose backlinks in section _index records too | covered | the same |
| BuildVersion | carry the build's semantic version | covered | command: the version is the package's, a semantic version, and the banner holds no other |
| BuildVersion | name the tool and the build's version, and nothing else | covered | the same |
| BuildVersion | not carry a version literal of its own | covered | the same |
| Bundles | copy non-markdown siblings of a section to its outdir | covered | bundles: the files beside a section's pages are at its address …; under a base URL with a path … |
| Bundles | expose .page.assets in the order they appear on disk (filename asc) | covered | bundles: the files beside a section's pages are at its address … |
| Bundles | expose the parent section's assets to leaf pages in the same bundle | covered | the same |
| Bundles | expose .section.assets matching .page.assets for the enclosing section | covered | the same |
| Bundles | NOT copy assets from a directory that has no markdown files | covered | bundles: data, templates, hidden files, and files in a directory with no page are not published |
| Bundles | NOT treat YAML / TOML / HTML files as bundle assets | covered | the same |
| Bundles | not leak ancestor-bundle assets into a sub-bundle | covered | bundles: a section has its own files and not those of the sections above and below it |
| Bundles | give root content its assets at the dst root, no html prefix | covered | the same; bundles: under a base URL with a path … |
| Bundles | resolve bare imageVariants paths against the page's bundle dir | covered | media: the test of that name |
| Bundles | resolve bare imageDims paths against the page's bundle dir | covered | media: the test of that name |
| Bundles | expose an empty .page.assets when the section has no bundle assets | covered | bundles: a section with no files has an empty list … |
| Cascade | apply root _index cascade to every descendant page | covered | graph: an index passes front matter down to every page under it, and nothing to itself |
| Cascade | apply nested-section cascade only to descendants of that section | covered | graph: a nearer section's value wins … |
| Cascade | let a page's own frontmatter override a cascaded value | covered | the same |
| Cascade | let a nearer ancestor's cascade override a farther ancestor's | covered | the same |
| Cascade | NOT apply a section's own cascade to its own _index.md | covered | graph: an index passes front matter down …; a nearer section's value wins … |
| Cascade | leave the rendered frontmatter unchanged when no cascade is declared anywhere | ported | graph: an index passes front matter down … now also once the cascade is gone |
| CommentsSlot | expose [comments] config to templates | ported | render: a settings table such as [comments] is under .site, now with a second key, in capitals and small letters |
| CommentsSlot | be absent when no [comments] section is configured | covered | the same |
| DataFiles | expose a single top-level TOML data file | covered | source: a TOML data file is at its name; numbers: a number in a data file prints as it was written … |
| DataFiles | load YAML data files alongside TOML | covered | source: YAML data files are read beside TOML ones |
| DataFiles | namespace nested directories under .site.data | covered | source: directories under the data directory nest |
| DataFiles | let a site key override a theme's same-named data file | covered | source: the site's data file replaces a theme's of the same name, whole |
| DateArchives | emit `/<year>/` archive pages when dateArchives = true | covered | collect: dateArchives makes a page for each year and month … |
| DateArchives | emit `/<year>/<month>/` archive pages when date-month layout is present | covered | the same |
| DateArchives | skip date archives entirely when dateArchives is unset / false | ported | collect: there are no pages of years unless dateArchives asks … now with both layouts, unset and false |
| DateArchives | exclude pages without explicit date frontmatter from date archives | covered | collect: dateArchives makes a page for each year and month … |
| Dates | parse a full ISO-8601 .page.date and expose format helpers | ported | render: a page's date is given in each form … now also with `Z` |
| Dates | parse a plain YYYY-MM-DD .page.date as midnight UTC | covered | the same |
| DeferredShortcode | expand with access to .page.title from the enclosing file | covered | render: a shortcode is expanded before Markdown, and a deferred one after it … |
| DeferredShortcode | list section children via .page.pages on a section _index | covered | shortcode: a deferred shortcode can list the pages of its section; graph: an index's record has its pages and sections wherever it is met … |
| DeferredShortcode | expose .site.title from a deferred shortcode | covered | render: a shortcode is expanded before Markdown, and a deferred one after it … |
| DeferredShortcode | be a no-op when no [~ marker appears in the rendered content | covered | the same; shortcode: html with no deferred shortcodes is unchanged |
| DeferredShortcode | the classic preprocessor should still work unchanged | covered | render: a shortcode is expanded before Markdown, and a deferred one after it … |
| DuplicateHeadingId | get a numeric suffix rather than a duplicate id | covered | markup: a repeated heading's id is numbered |
| DuplicateHeadingId | keep counting past the second | covered | the same |
| DuplicateHeadingId | not disturb a document whose headings are all distinct | covered | markup: headings that differ have the ids of their words |
| DuplicateHeadingId | leave no duplicate id anywhere in the page | covered | markup: a repeated heading's id is numbered |
| DuplicateHeadingId | skip a suffix that a real heading has already taken | covered | markup: a number another heading already has is passed over |
| DuplicateHeadingId | dedupe an explicit id, which shares the same namespace | changed | 1. markup: attributes are text, as on GitHub |
| DuplicateHeadingId | resolve a type and its constructor separately under the github style | covered | markup: ids that differ only in case are one id |
| DuplicateHeadingId | carry the suffix into the page TOC, not just the HTML | covered | markup: a heading's id is the one in the HTML and in the contents |
| ExcludeDirs | skip a named top-level subdirectory during the site walk | covered | source: excludeDirs leaves out a directory at the top |
| ExcludeDirs | accept a single string as well as an array | covered | source: excludeDirs may be one string |
| ExcludeDirs | skip a nested path (multi-segment exclude) | covered | source: excludeDirs leaves out a nested directory and not its parent |
| ExcludeDirs | tolerate entries that point at nonexistent directories | covered | source: excludeDirs may name directories that are not there |
| Feeds | emit a site-wide feed.xml at the root | covered | outputs: the site's feed has its pages, the newest first … |
| Feeds | emit per-section feed.xml inside each section directory | covered | outputs: each section that has pages has a feed …; with htmlDir a section's feed is beside the section's page … |
| Feeds | skip per-section feed for sections with no non-_index pages | covered | outputs: each section that has pages has a feed … |
| Feeds | emit a `<link rel="enclosure">` per entry when a page declares audio: frontmatter | covered | outputs: a page's audio is an enclosure of its entry … |
| Feeds | respect feeds = false to disable feed emission | covered | outputs: feeds = false leaves every feed out |
| FuturePosts | skip future-dated posts by default | ported | render: a page dated in the future is left out … now also of `.section.pages` |
| FuturePosts | include future-dated posts when --future is passed | covered | the same; command: build takes its options in any order |
| FuturePosts | never skip pages relying on mtime-fallback for .page.date | covered | the same: its home page has no date, and its file is newer than the time of the build |
| GlobalRootScope | be reachable as $.site.authorsPath inside a for-loop body | covered | collect: inside a loop .site.authorsPath is reached from the root … |
| GlobalRootScope | fail because `.` is the loop element, not the page | covered | the same |
| GlobalRootScope | also be reachable via $.site.authorsPath inside a for-loop | covered | the same |
| HeadingShift | still apply to a page that says nothing | covered | render: a page's headings are moved by the site's shift, or by its own |
| HeadingShift | override the site value | covered | the same |
| HeadingShift | override upward as well as downward | covered | the same |
| HeadingShift | take a quoted value, since a frontmatter number may arrive as a string | covered | the same |
| HeadingShift | fall back to the site value when the frontmatter is not a number | covered | the same |
| HeadingShift | shift only the page that asked, not its neighbours | covered | render: a page's shift is its own alone |
| Highlighter | highlight fenced code blocks when `grammars/<lang>.tmLanguage.json` is present | covered | markup: code is highlighted by a grammar the site has |
| Highlighter | leave plain `<pre><code>` alone when the language has no grammar | covered | markup: code in a language without a grammar is plain and escaped. Python, which the Scala test uses, has a grammar now (18) |
| Highlighter | skip highlighting entirely when no grammars/ directory exists | changed | 18. markup: a site without grammars has juicer's … |
| Highlighter | skip a malformed grammar without failing the whole build | covered | markup: a grammar that is not JSON is a warning at its line, and the others are used |
| Highlighter | colour a string's quotes as the string, not as punctuation | covered | markup: a string's quotes are coloured as the string |
| Highlighter | read \w as Unicode, so an accented identifier is one token | covered | markup: an accented word is one word to a grammar |
| I18n | expose .page.lang derived from `content/<lang>/` when languages is set | covered | languages: a page's language is the directory it is in, and its address has it |
| I18n | leave .page.lang empty for single-language sites | covered | languages: a site with one language has none on its pages … |
| I18n | expose .page.translations linking same-stem pages across languages | covered | languages: a page's translations are the pages at its place in the other languages; a page and a section of one name are not translations … |
| I18n | resolve i18n strings via the i18n template helper | covered | host: a word is the language's, then the default language's, then its own key; languages: i18n, relLangURL and absLangURL go by the page's language … |
| I18n | fall back to the literal key when no translation exists | ported | languages: a site with one language has the words of the default language, though its pages have none |
| I18n | publish the default language at the root under defaultLanguageInRoot | covered | languages: the default language is at the top of the site …; under htmlDir a language's pages are in it … |
| I18n | give default-language translation links no prefix under defaultLanguageInRoot | covered | languages: a page's translations …; a page and a section of one name are not translations … |
| I18n | emit hreflang alternates in the sitemap for multilingual pages | covered | languages: the sitemap has each page's translations beside it … |
| I18n | leave the sitemap free of hreflang for single-language sites | covered | languages: the sitemap of a site with one language has no translations in it |
| I18n | load i18n dictionaries shipped by the active theme, site overriding | covered | host: a site's words are over its themes', key by key |
| I18n | let an earlier theme in the chain override an inherited theme's i18n | covered | the same |
| I18n | scope .site.root to the page's language for multilingual navigation | covered | languages: .site has the pages, the root and the navigation of the page's language |
| I18n | write per-section feeds at the prefix-free path under defaultLanguageInRoot | covered | languages: each language has feeds of its own pages … |
| I18n | prefix a site-relative path with the language segment via relLangURL | covered | languages: i18n, relLangURL and absLangURL go by the page's language … |
| I18n | render theme chrome via the default-language fallback on a single-language site | ported | languages: a site with one language has the words of the default language … |
| I18n | expose .page.languages with a switch URL and current flag for every language | covered | languages: a page can be changed to every language … |
| I18n | keep prev/next navigation within a single language | covered | languages: previous, next, parent and ancestors stay within a language; graph: previous and next go through a section's index … |
| ImageDimensions | read a PNG header | covered | images: an image's size is in its header, whatever follows |
| ImageDimensions | read a GIF89a header | covered | the same |
| ImageDimensions | read a baseline JPEG SOF0 header | ported | the same, now also with an empty segment first and one component |
| ImageDimensions | read a WebP VP8X header | covered | the same |
| ImageDimensions | return None for an unrecognized blob | covered | images: bytes that begin like no image are not one |
| ImageDimensions | return None for an empty / too-short blob | covered | the same |
| ImageDimsBuiltin | read dimensions of a static-shipped image | covered | images: imageDims answers a map, which is empty where there is no size |
| ImageDimsBuiltin | return an empty map when the image is missing | covered | the same |
| ImageVariantGenerator | return passthrough only when feature is disabled | covered | images: without [images] an image has its size and no copies |
| ImageVariantGenerator | return passthrough only when the backend is Unavailable | not applicable | The encoders are part of juicer, and cannot be missing as ImageMagick can |
| ImageVariantGenerator | return passthrough only when the source is missing | ported | images: srcset lists the copies of one format, now also what a missing image has |
| ImageVariantGenerator | generate variants in (format, width) order with the stub backend | covered | images: copies are made in the order of the formats and then of width, none wider than the image |
| ImageVariantGenerator | memoise per build — second call returns the same VariantSet | ported | images: an image that many pages ask for is worked on once in a build |
| ImageVariantGenerator | build a comma-separated url + w descriptor list | ported | images: srcset lists the copies of one format, now each of the three |
| ImageVariantGenerator | return empty when the requested format isn't configured | covered | the same |
| ImageVariants | return Disabled when [images] is absent | covered | images: copies are made only where [images] says enabled |
| ImageVariants | return Disabled when [images] enabled = false | covered | the same |
| ImageVariants | use DefaultEnabled values when only enabled = true is set | covered | the same |
| ImageVariants | honour widths, formats, quality, and cacheDir overrides | covered | images: [images] sets the widths, formats, quality and directory |
| ImageVariants | clamp quality to 1..100 and drop bogus widths | changed | M7. images: a setting that makes no sense is an error at its line. A width given twice still counts once |
| ImageVariants | drop unknown format names silently | changed | M7. images: a setting that makes no sense is an error at its line |
| ImageVariants | be deterministic and 16 hex chars | covered | images: the name of the hash and its values are the usual ones |
| ImageVariants | differ for different inputs | covered | the same |
| ImageVariants | produce the FNV-1a 64 reference value for the empty input | covered | the same |
| ImageVariants | follow the `<stem>-<width>w.<hash>.<ext>` scheme | covered | colours: a copy's name has the image, the format, the quality and the version of how it is made |
| ImageVariants | use the source ext for `original` | finding | A copy of `photo.JPEG` is `.jpg` here, and `.JPEG` in the Scala juicer; for `jpg` they agree |
| ImageVariants | map known formats to canonical extensions | ported | images: a copy has the type and extension of its format, and one in the original's those of the original |
| ImageVariants | type known sources for `original` | ported | the same |
| ImageVariants | return empty for unrecognised source extensions | not applicable | A file of an unknown format has no copies, and so none without a type. images: a file that juicer does not know the format of is used as it is |
| ImageVariants | look up MIME for named formats | ported | images: a copy has the type and extension of its format … |
| ImageVariantsBuiltin | emit a passthrough-only set when [images] is absent | ported | media: a template is given every copy of an image with its width, format and type, and each is published |
| ImageVariantsBuiltin | generate webp + original variants when [images] enabled = true | ported | the same |
| ImageVariantsBuiltin | build a comma-separated url + width descriptor list | covered | images: srcset lists the copies of one format; media: a build keeps the copies it made, and makes them once |
