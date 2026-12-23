---
title: Blocks
summary: Everything else that Markdown has.
date: 2026-01-01
---

# A first heading

## What's this? A heading, with `code_name` & more_words

### Hello, World: A/B

#### Level four

##### Level five

###### Level six

A paragraph with **strong**, *emphasis*, ~~struck out~~, `code`, <https://example.com>, "quotation marks",
an ellipsis... and a dash -- here :rocket:.
A line broken\
by hand, and a footnote[^one] with another[^two].

[^one]: The first footnote.
[^two]: The second, of two paragraphs.

    This is the other one, with `code`.

Term
: What it means.

Another term
: What it means here.
: A second meaning.

- a list
  - in a list
- [x] done
- [ ] not done

1. first
2. second

   with a paragraph

> A quotation
>
> - with a list

| Left | Middle | Right |
|:-----|:------:|------:|
| a    | b      | `a b`  |
| a longer cell | **strong** | 3 |

---

```toml
title = "Highlighted"   # and a comment
```

```
no language
```

    indented
    code

```console
$ juicer build
done
```

![An image](/juicer-logo.png "Its title")
