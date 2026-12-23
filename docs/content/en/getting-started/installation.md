---
title: Installation
summary: Install juicer with Homebrew, from a release's package, or from source, and add a theme.
weight: 10
---

juicer is one program. It runs on Macs with Apple silicon and on Linux on arm64.

## Homebrew (recommended)

```bash
brew install sysl-lang/tap/juicer
```

This installs the libraries juicer needs too. See what you got:

```bash
juicer --version
```

If you have juicer 0.4 from `edadma/tap`, remove it first with `brew uninstall juicer`.

## A release's package

Each [release](https://github.com/sysl-lang/juicer/releases) has a package for each system: `macos-arm64`, for macOS 15 and later, and `linux-arm64`, for Ubuntu 24.04, Debian 13 and other systems of their age or newer. It holds the program, the themes and the licences, laid out to go into `/usr/local`.

On Ubuntu or Debian:

```bash
sudo apt-get install libavif16 liblcms2-2 libonig5 libuv1t64 libwebp7 libyaml-0-2
curl -fsSL https://github.com/sysl-lang/juicer/releases/download/v0.5.0/juicer-0.5.0-linux-arm64.tar.gz |
  sudo tar -xz -C /usr/local --strip-components=1
```

These are the libraries juicer is linked with: libavif, Little CMS, Oniguruma, libuv, libwebp and libyaml. The package for macOS looks for them where Homebrew has them, so there the formula is the simpler way.

`SHA256SUMS`, beside the packages, has their checksums.

## From source

Building takes [sysl](https://sysl.sh/) 0.22 or later, clang, and the same libraries with their headers. On macOS:

```bash
brew install sysl-lang/tap/sysl libavif libuv libyaml little-cms2 oniguruma webp
```

On Ubuntu or Debian, the libraries are `libavif-dev liblcms2-dev libonig-dev libuv1-dev libwebp-dev libyaml-dev`. Then:

```bash
git clone https://github.com/sysl-lang/juicer.git
cd juicer
sysl build .
```

This leaves the program, `juicer`, in the repository.

There is no package for Linux on x86-64 yet, nor a sysl to build one with.

## Adding a theme

A site's themes are in its own `themes/` directory, so that it is built with the same ones everywhere. The [official themes](/themes/) come with juicer, in `share/juicer/themes`. Copy the one you want, and `juicercommon`, which all of them share:

```bash
mkdir -p themes
cp -R "$(brew --prefix juicer)"/share/juicer/themes/{juicercommon,juicerdocs} themes/
```

With the package in `/usr/local`, they are in `/usr/local/share/juicer/themes`. Then name the theme in `site.toml`:

```toml
theme = "juicerdocs"
```

[`juicer theme add`](/reference/cli/#theme-add) fetches a theme from a git repository instead, and `juicer theme upgrade` fetches it again later:

```bash
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicercommon --ref v0.5.0
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicerdocs --ref v0.5.0
```

## Other programs

juicer runs these if a site needs them, and builds any other site without them:

| Program | For |
|---|---|
| `git` | `juicer theme add` and `juicer theme upgrade` |
| `sass`, `esbuild` | a site with [`[assets]`](/reference/config/#assets--sass--esbuild-pipeline): `brew install dart-sass esbuild`, or `npm install -g sass esbuild` |

Next: [build a small site](/getting-started/quickstart/).
