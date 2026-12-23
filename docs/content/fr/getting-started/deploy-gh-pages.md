---
title: Déployer sur GitHub Pages
summary: Un workflow GitHub Actions qui construit votre site à chaque push et le publie sur GitHub Pages.
weight: 40
---

Ce workflow construit votre site avec juicer sur les machines de GitHub et le publie sur GitHub Pages. Il n'installe
que juicer et ses bibliothèques, et il n'y a pas de branche `gh-pages` à entretenir.

Il part d'un site que `juicer build -s docs` construit déjà. Si le vôtre n'en est pas là, commencez par le
[démarrage rapide](/fr/getting-started/quickstart/).

## Mise en place

[= steps =]
## Versionnez le site et ses thèmes

Le workflow attend le site dans `docs/`. S'il est ailleurs, changez `-s docs`. Les thèmes qu'il utilise doivent être
dans le dépôt eux aussi, dans le `themes/` du site.

## Activez GitHub Pages

Dans le dépôt, sous **Settings → Pages**, réglez **Source** sur **GitHub Actions**. « Deploy from a branch » ne
fonctionne pas avec ce workflow.

## Ajoutez le workflow

Mettez ceci dans `.github/workflows/docs.yml` :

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

## Poussez

L'exécution est sous l'onglet **Actions** du dépôt, et donne l'adresse du site une fois qu'il est publié.
[= /steps =]

## Ce qu'il fait

- **À chaque push sur `main`**, il construit le site et le publie. Pour une autre branche, changez `branches`.
- **Sur une pull request**, il construit seulement ; une erreur dans le site se voit ainsi avant la fusion.
- **La machine est une machine Arm**, `ubuntu-26.04-arm`, car juicer n'a pas encore de paquet pour x86-64. Les machines
  Arm de GitHub sont gratuites pour les dépôts publics.
- **La version de juicer est fixée** : une nouvelle version ne change votre site que lorsque vous changez
  `JUICER_VERSION`.
- **`configure-pages` donne l'adresse du site**, que `-b` transmet à la place de `baseURL`. Elle est juste pour le site
  d'un projet (`https://vous.github.io/projet/`), pour celui d'un utilisateur ou d'une organisation
  (`https://vous.github.io/`), et pour un domaine à vous.

### Sass et esbuild

Un site avec [`[assets]`](/fr/reference/config/#assets--pipeline-sass--esbuild) demande une étape de plus avant la
construction :

```yaml
      - run: npm install --global sass esbuild
```

### Images redimensionnées

Les copies que fait [`[images]`](/fr/reference/config/) sont dans le répertoire `juicer-images/` du site, et sont publiées avec lui.
Pour les garder d'une exécution à l'autre, afin que seules les nouvelles images prennent du temps, mettez ceci avant la
construction :

```yaml
      - uses: actions/cache@v6
        with:
          path: |
            _site/juicer-images
            _site/.juicer-files
          key: images-${{ github.run_id }}
          restore-keys: images-
```

Si le site règle `cacheDir`, que son nom ne commence pas par un point : `upload-pages-artifact` laisse ces répertoires de
côté.

## Un domaine à vous

[= steps =]
## Donnez le domaine à GitHub

Sous **Settings → Pages → Custom domain**, saisissez-le et enregistrez. Le workflow ne change pas, et il n'y a pas de fichier
`CNAME` à écrire : GitHub l'ignore dans un site publié par Actions.

## Faites pointer le domaine vers GitHub Pages

Pour un sous-domaine, comme `docs.example.com`, créez un enregistrement `CNAME` vers `<owner>.github.io`. Pour
`example.com` lui-même, créez quatre enregistrements `A` :

```
185.199.108.153
185.199.109.153
185.199.110.153
185.199.111.153
```

La page de GitHub sur les [domaines personnalisés](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)
donne aussi ceux pour IPv6.

## Activez HTTPS

Quand GitHub a vérifié le domaine, cochez **Enforce HTTPS** au même endroit. Relancez ensuite le workflow, pour que le site
soit construit avec sa nouvelle adresse.
[= /steps =]

## Quand quelque chose ne va pas

### `configure-pages` échoue avec « Get Pages site failed »

Pages n'est pas activé, ou sa source n'est pas GitHub Actions. Voyez la deuxième étape ci-dessus.

### La construction dit qu'un thème n'est pas installé

Le thème n'est pas dans le dépôt. Versionnez le `themes/` du site, avec `juicercommon` et tout autre thème dont le
vôtre hérite.

### Des liens ou des images ne mènent nulle part

Le site d'un projet est sous `/<repo>/`, et une adresse qui commence par `/` dans un gabarit l'omet. Écrivez-la avec
`relURL` : `<img src="{{ relURL '/img/x.png' }}">`. Dans le Markdown, juicer s'en charge. Pour voir le site tel qu'il sera,
servez-le sous le même chemin :

```bash
juicer serve -s docs -b http://localhost:8080/<repo>/
```

### `juicer: error while loading shared libraries`

L'étape qui installe les bibliothèques manque ou a été modifiée. Leurs noms sont ceux d'Ubuntu 24.04 et 26.04 : gardez `runs-on` à `ubuntu-24.04-arm` ou `ubuntu-26.04-arm`.
