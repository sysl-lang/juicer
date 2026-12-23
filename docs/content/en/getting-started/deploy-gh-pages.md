---
title: Deploy to GitHub Pages
summary: A GitHub Actions workflow that builds your site on every push and publishes it on GitHub Pages.
weight: 40
---

This workflow builds your site with juicer on GitHub's machines and publishes it on GitHub Pages. Nothing is
installed but juicer and its libraries, and there is no `gh-pages` branch to look after.

It takes a site that already builds with `juicer build -s docs`. If yours does not yet, start with the
[Quickstart](/getting-started/quickstart/).

## Set it up

[= steps =]
## Commit the site and its themes

The workflow expects the site in `docs/`. If it is somewhere else, change `-s docs`. The themes it uses have
to be in the repository too, in the site's `themes/`.

## Turn GitHub Pages on

In the repository, under **Settings → Pages**, set **Source** to **GitHub Actions**. "Deploy from a branch" does
not work with this workflow.

## Add the workflow

Put this in `.github/workflows/docs.yml`:

```yaml
name: Docs

on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:

env:
  JUICER_VERSION: 0.5.0

concurrency:
  group: docs-${{ github.ref }}

jobs:
  build:
    runs-on: ubuntu-26.04-arm
    permissions:
      contents: read
      pages: read
    steps:
      - uses: actions/checkout@v7

      - name: Install juicer
        run: |
          sudo apt-get update -q
          sudo apt-get install -y -q libavif16 liblcms2-2 libonig5 libuv1t64 libwebp7 libyaml-0-2
          curl -fsSL "https://github.com/sysl-lang/juicer/releases/download/v$JUICER_VERSION/juicer-$JUICER_VERSION-linux-arm64.tar.gz" |
            sudo tar -xz -C /usr/local --strip-components=1

      - id: pages
        uses: actions/configure-pages@v6

      - name: Build the site
        run: juicer build -s docs -d _site -b "${{ steps.pages.outputs.base_url }}/"

      - uses: actions/upload-pages-artifact@v5
        with:
          path: _site

  deploy:
    if: github.event_name != 'pull_request'
    needs: build
    runs-on: ubuntu-latest
    permissions:
      pages: write
      id-token: write
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v5
```

## Push

The run is under the repository's **Actions** tab, and shows the address of the site when it has been
published.
[= /steps =]

## What it does

- **On a push to `main`** it builds the site and publishes it. For another branch, change `branches`.
- **On a pull request** it only builds, so a mistake in the site shows before it is merged.
- **The machine is an Arm one**, `ubuntu-26.04-arm`, because juicer has no package for x86-64 yet. GitHub's Arm
  machines are free for public repositories.
- **juicer's version is fixed**, so a new release changes your site only when you change `JUICER_VERSION`.
- **`configure-pages` gives the site's address**, which `-b` passes on in place of `baseURL`. It is right for a
  project's site (`https://you.github.io/project/`), for a user's or an organization's (`https://you.github.io/`),
  and for a domain of your own.

### Sass and esbuild

A site with [`[assets]`](/reference/config/#assets--sass--esbuild-pipeline) needs one more step before the
build:

```yaml
      - run: npm install --global sass esbuild
```

### Resized images

The copies that [`[images]`](/reference/config/) makes are in the site's `juicer-images/` directory, and are published with it. To
keep them from one run to the next, so that only new pictures take time, put this before the build:

```yaml
      - uses: actions/cache@v6
        with:
          path: |
            _site/juicer-images
            _site/.juicer-files
          key: images-${{ github.run_id }}
          restore-keys: images-
```

If the site sets `cacheDir`, do not let its name begin with a dot: `upload-pages-artifact` leaves such directories out.

## A domain of your own

[= steps =]
## Tell GitHub the domain

Under **Settings → Pages → Custom domain**, enter it and save. The workflow does not change, and there is no `CNAME` file
to write: GitHub ignores one in a site that is published by Actions.

## Point the domain at GitHub Pages

For a subdomain, such as `docs.example.com`, make a `CNAME` record to `<owner>.github.io`. For `example.com`
itself, make four `A` records:

```
185.199.108.153
185.199.109.153
185.199.110.153
185.199.111.153
```

GitHub's page on [custom domains](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)
has the records for IPv6 too.

## Turn HTTPS on

When GitHub has checked the domain, tick **Enforce HTTPS** in the same place. Then run the workflow again, so that the
site is built with its new address.
[= /steps =]

## When something goes wrong

### `configure-pages` fails with "Get Pages site failed"

Pages is not turned on, or its source is not GitHub Actions. See the second step above.

### The build says that a theme is not installed

The theme is not in the repository. Commit the site's `themes/`, with `juicercommon` and any other theme that
yours inherits.

### Links or pictures lead nowhere

A project's site is under `/<repo>/`, and an address in a template that begins with `/` leaves that out. Write
it with `relURL`: `<img src="{{ relURL '/img/x.png' }}">`. In Markdown, juicer sees to it. To see the site as it will be,
serve it under the same path:

```bash
juicer serve -s docs -b http://localhost:8080/<repo>/
```

### `juicer: error while loading shared libraries`

The step that installs the libraries is missing or was changed. Their names are those of Ubuntu 24.04 and 26.04: keep `runs-on` at `ubuntu-24.04-arm` or `ubuntu-26.04-arm`.
