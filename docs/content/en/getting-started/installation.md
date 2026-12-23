---
title: Installation
summary: Install juicer with Homebrew, grab a release binary, or build it from source.
weight: 10
---

## Homebrew (recommended)

juicer is a tool, so it installs as one:

```bash
brew tap edadma/tap
brew trust edadma/tap
brew install edadma/tap/juicer
```

`brew trust` is Homebrew's gate on third-party taps — it trusts only its own core and cask by default, and refuses to read a formula from any other tap until you say so.

Check what you got:

```bash
juicer --version
```

## A release binary

Every release attaches a plain executable for macOS on Apple silicon and Linux on x86_64 and arm64. Download it from the [releases page](https://github.com/sysl-lang/juicer/releases), make it executable, and put it on your `PATH`:

```bash
chmod +x juicer-*
mv juicer-* /usr/local/bin/juicer
```

It needs the shared libraries libuv, libyaml, oniguruma, libwebp, libavif and Little CMS, which the Homebrew formula installs for you. `sass` and `esbuild` are optional, for sites that build their [assets](/reference/config/#assets--sass--esbuild-pipeline).

## From source

Any other platform builds from the repo:

```bash
git clone https://github.com/sysl-lang/juicer.git
cd juicer
sysl build .
```

That leaves a standalone binary, `juicer`, in the repository. Building needs [sysl](https://sysl.sh/) and the libraries juicer links: libuv, libyaml, oniguruma, libwebp, libavif and Little CMS.

## Verifying the install

The smoke test is a build of the smallest site in the repo:

```bash
juicer build -s docs/demos/minimal
ls docs/demos/minimal/public
```

You should see an `index.html` and a `static/` mirror.
