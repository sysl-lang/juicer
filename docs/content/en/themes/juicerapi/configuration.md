---
title: Configuration
summary: The page frontmatter that juicerapi's two layouts read, the ids that headings get, and what makes the signatures highlight.
weight: 10
---

juicerapi inherits juicerdocs, so **every** juicerdocs setting applies unchanged
— the palette, `logo` and `math` under `[juicerdocs]`, `customCSS`, `repoURL` —
and so do its sidebar and its search. See
[juicerdocs → Configuration](/themes/juicerdocs/configuration/) for those. This
page covers only what is specific to generated API pages.

## Heading ids

Heading ids are GitHub's, so `### starts_with` is `#starts_with` on the site and in
the repository, and the per-page symbol index is right in both. A type and the
function that constructs it conventionally share a name; the second heading of a
name gets a number, `#buf-1`.

## Page frontmatter

### `headingShift`

```yaml
headingShift: 0
```

Overrides the site-wide `headingShift` for one page. The site default is `2`,
which assumes the layout supplies the `<h1>` and an author's `#` is a subsection
of the page title. A generated body does not fit that assumption: its `##` groups
are already meant to be `<h2>`, and they must land at the same levels here as
they do when the file is read in the repository.

Set it on every generated page, or once in the `cascade` of their section.

### The `api-module` layout

```yaml
---
title: bristle.text
layout: api-module
headingShift: 0
module: bristle.text
summary: Searching, splitting and trimming over UTF-8 strings.
package: bristle
coordinate: github.com/example/bristle
requires: "{}"
since: "0.1.0"
---
```

| Key | Required | What it does |
|---|---|---|
| `layout` | yes | must be `api-module` |
| `title` | yes | the browser title and the sidebar entry |
| `module` | no | the dotted module path — sets the big mono heading and the **Import** line, `import` and the path, which one click selects |
| `summary` | no | the lead paragraph, run through markdown. Without it the lead is the beginning of the body |
| `package` | no | the package a module outside the standard library came from |
| `coordinate` | no | that package's dependency coordinate |
| `requires` | no | the capability clause, shown in the metadata strip |
| `since` | no | the version the module first appeared in |

With no `module`, the heading falls back to `title` and the import line is
omitted. The metadata strip renders only the rows that are present, and disappears
entirely when none of the four is.

### The `api-index` layout

```yaml
---
title: Bristle
layout: api-index
headingShift: 0
summary: A small library for text and byte buffers.
version: 0.4.0
---
```

`version` renders a "Generated from …" line under the lead. The module list is the
page **body**, not something the template walks out of the section graph — the
generated Markdown has to stand on its own when GitHub renders it with no theme,
so a list only this template could produce would be a list missing from the
artifact people actually read in the repo.

## Syntax highlighting

Signatures highlight if there is a grammar for the language that their blocks are
fenced with. juicer has the grammars of the common languages, sysl among them; for
another, drop a `<lang>.tmLanguage.json` into `grammars/` at the site root. With no
grammar the signature renders as plain preformatted text, correctly styled — highlighting
is the one thing here that degrades rather than breaks.
