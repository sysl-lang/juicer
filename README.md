# juicer

A static site generator written in [sysl](https://sysl.sh): Markdown content, TOML configuration and
themes in, a finished site out.

**Status: early. It reads a site and reports mistakes in it, and cannot render one yet.** This is the port of the Scala
[juicer](https://github.com/edadma/juicer), which is the one to use until this one replaces it.

It is built on sysl's own packages: [markdown](https://github.com/sysl-lang/markdown),
[highlighter](https://github.com/sysl-lang/highlighter) and
[squiggly](https://github.com/sysl-lang/squiggly), the template language juicer's themes are written
in.

## Building

It needs sysl 0.22.0 or later, and libyaml, libwebp and libavif (`brew install libyaml webp libavif`,
or Debian's `libyaml-dev libwebp-dev libavif-dev`).

```
sysl build .
./juicer config -s <site>
```

`config` prints a site's settings. `build` and `serve` read the whole site and report the first
mistake as `juicer: <file>:<line>: <message>`, then stop without writing anything. `sysl test .` runs
the tests.

## License

ISC. See [LICENSE](LICENSE).
