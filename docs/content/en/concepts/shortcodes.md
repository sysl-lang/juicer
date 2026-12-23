---
title: Shortcodes
summary: Markdown-embeddable templates for callouts, tabs, embeds, and more.
weight: 40
---

Shortcodes let authors invoke HTML templates from inside markdown without writing raw HTML. They use a bracket-equals syntax to avoid collisions with both markdown and squiggly:

```markdown
\[= shortcode-name positional "another arg" key="value" =]
optional body content
\[= /shortcode-name =]
```

The body content is captured raw and exposed to the template as `.content`; positional args become `.args` (a list); named args become `.<name>`.

A shortcode without a body closes itself: `\[= kbd "Ctrl+K" /=]`. A value is in double or single quotes, on one line; a backslash before a quotation mark keeps it part of the value. The quotes may be left out when the value has only letters, digits, `_`, `-`, `:` and `/`, and doesn't begin with `/`. Giving the same named argument twice is an error.

## What juicerdocs ships

juicerdocs styles a useful set that every bundled theme has (the templates are in `juicercommon`). Some examples:

[= note =]
**Note callouts** like this one are written with `\[= note =] ... \[= /note =]`. We have `tip`, `warning`, and `danger` variants for different colors and icons.
[= /note =]

[= tip =]
**Tip:** if you author a lot of structured docs, the `steps`, `tabs`, and `filetree` shortcodes save you a lot of HTML.
[= /tip =]

[= warning =]
**Watch out:** shortcodes are read *before* markdown is parsed, so one written inside a code block or a code span is expanded there too. To show the syntax itself, put a backslash before the bracket: `\\[=` or `\\[~`.
[= /warning =]

[= danger =]
**Don't do this:** never expose a shortcode that takes user input straight into HTML. Run it through `htmlEscape`; `markdownify` is no protection, since HTML passes through it.
[= /danger =]

## Tabs

The `tabs` / `tab` pair gives tabbed content. Useful for showing several ways to do the same thing:

[= tabs =]
[= tab "Homebrew" =]
```bash
brew install sysl-lang/tap/juicer
```
[= /tab =]
[= tab "From source" =]
```bash
git clone https://github.com/sysl-lang/juicer.git
cd juicer
sysl build .
```
[= /tab =]
[= /tabs =]

## Steps

Use `\[= steps =]` and write `## Step name` headings inside; they're auto-numbered:

[= steps =]
## Install Juicer

Run `brew install sysl-lang/tap/juicer` and verify with `juicer --help`.

## Make a site directory

Create `site.toml`, a `content/` folder, and `layouts/_default/`.

## Build & serve

Run `juicer serve -s .` and open <http://localhost:8080>.
[= /steps =]

## File trees

`\[= filetree =]` is just a monospace box — paste a tree-style listing inside:

[= filetree =]
my-site/
├── content/
│   ├── _index.md
│   └── about.md
├── layouts/
│   └── _default/
│       ├── file.html
│       └── folder.html
└── site.toml
[= /filetree =]

## Inline pieces

Press [= kbd "Ctrl+K" /=] to focus search. Tag your alpha pages with [= badge "alpha" /=] so readers know.

## Collapsible sections

Great for FAQs and "show me the long version":

[= collapse "Why no JSON frontmatter?" =]
The frontmatter format is YAML because YAML covers the use case fluently and supporting three formats (YAML, TOML, JSON) triples the surface area to keep correct. JSON inside markdown is also visually noisy.
[= /collapse =]

[= collapse "What about TOML frontmatter?" =]
Same answer. Site config is TOML; per-page metadata is YAML; it's two formats but they live in different files, and the line is easy to remember.
[= /collapse =]

## Buttons

For landing pages and CTAs:

[= buttons =]
[= button "Get started" href="/getting-started/" primary="true" /=]
[= button "Browse on GitHub" href="https://github.com/sysl-lang/juicer" /=]
[= /buttons =]

## GitHub repo cards

`\[= github "owner/repo" /=]` renders a clickable card:

[= github "sysl-lang/juicer" /=]

## YouTube embeds

`\[= youtube "<video-id>" /=]` embeds a privacy-respecting iframe (`youtube-nocookie.com`).

## Writing your own

Drop a template at `<theme>/shortcodes/<name>.html` (or `<site>/shortcodes/<name>.html`). Inside, you have access to:

| Var       | What |
|-----------|------|
| `.args`   | Positional arguments — a list of strings |
| `.<name>` | Each named argument by its key |
| `.content`| The body, if the shortcode is delimited |

Use the `markdownify` builtin to render the body as markdown:

```squiggly
<div class="my-callout">
  {{ markdownify .content }}
</div>
```

Links and images in the body work as they do in the rest of the page:
`[next](next.md)` leads to that page, a reference link finds its
definition anywhere in the page, and a link that leads nowhere is a
warning at the line of the call. The same goes for an argument that the
template passes to `markdownify` or `inlinify`. A link that the template
writes itself as HTML stays as it is: use `relURL` there. In a deferred
shortcode, Markdown taken from `.page` or `.site` has its relative links
from the top of the site, as in a layout.

## Two passes: immediate vs. deferred

Juicer runs shortcodes in **two passes**:

1. **Immediate** — the classic `\[= name =]` delimiter. Runs *before*
   markdown parsing, so the shortcode's output flows through the
   markdown parser. Best for shortcodes whose body is markdown (callouts,
   tabs, collapsible sections, …). The trade-off: this pass happens
   before the page + section + site pipeline assembles its data, so
   the shortcode template sees only `.args`, named keys, and
   `.content` — no `.page` or `.site`.
2. **Deferred** — the `\[~ name ~]` delimiter. Runs *after* the
   pipeline finishes, on the already-rendered HTML body. The
   shortcode template can reach `.page.title`, `.page.pages`,
   `.page.subsections`, and the full `.site.*`.
   Trade-off: the shortcode emits HTML directly (the markdown parser
   has already run), so pipe markdown through `markdownify` explicitly
   if you need it.

```markdown
\[= note =]Immediate — emits markdown that the parser then renders.\[= /note =]

\[~ pagebadge /~]
```

```squiggly
{{ // shortcodes/pagebadge.html — accesses .page.title, so must be
   //  invoked from the deferred pass.                              }}
<span class="badge">{{ .page.title }}</span>
```

Both passes look up templates in the same `shortcodes/` directory; the
delimiter chooses which pass runs the template. A template that
references neither `.page` nor `.site` can be invoked from either.
