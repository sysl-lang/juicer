---
title: Installation
summary: Installez juicer avec Homebrew, récupérez un binaire de version, ou compilez depuis les sources.
weight: 10
---

## Homebrew (recommandé)

juicer est un outil, et il s'installe comme tel :

```bash
brew tap edadma/tap
brew trust edadma/tap
brew install edadma/tap/juicer
```

`brew trust` est le garde-fou de Homebrew sur les dépôts tiers : il ne fait confiance qu'à ses propres `core` et `cask`, et refuse de lire une formule venant d'ailleurs tant que vous ne l'avez pas autorisée.

Vérifiez ce que vous avez obtenu :

```bash
juicer --version
```

## Un binaire de version

Chaque version publiée joint un exécutable autonome pour macOS sur Apple silicon et pour Linux en x86_64 et arm64. Téléchargez-le depuis la [page des versions](https://github.com/sysl-lang/juicer/releases), rendez-le exécutable et placez-le dans votre `PATH` :

```bash
chmod +x juicer-*
mv juicer-* /usr/local/bin/juicer
```

Il a besoin des bibliothèques partagées libuv, libyaml, oniguruma, libwebp, libavif et Little CMS, que la formule Homebrew installe pour vous. `sass` et `esbuild` sont facultatifs, pour les sites qui construisent leurs [ressources](/fr/reference/config/#assets--pipeline-sass--esbuild).

## Depuis les sources

Toute autre plateforme se construit depuis le dépôt :

```bash
git clone https://github.com/sysl-lang/juicer.git
cd juicer
sysl build .
```

Cela laisse un binaire autonome, `juicer`, dans le dépôt. La compilation requiert [sysl](https://sysl.sh/) et les bibliothèques que juicer utilise : libuv, libyaml, oniguruma, libwebp, libavif et Little CMS.

## Vérifier l'installation

Le test de fumée consiste à construire le plus petit site du dépôt :

```bash
juicer build -s docs/demos/minimal
ls docs/demos/minimal/public
```

Vous devriez voir un `index.html` et une copie de `static/`.
