---
title: Installation
summary: Installez juicer avec Homebrew, depuis le paquet d'une version ou depuis les sources, et ajoutez un thème.
weight: 10
---

juicer est un seul programme. Il tourne sur les Mac à puce Apple et sous Linux sur arm64.

## Homebrew (recommandé)

```bash
brew install sysl-lang/tap/juicer
```

Cette commande installe aussi les bibliothèques dont juicer a besoin. Vérifiez ce que vous avez obtenu :

```bash
juicer --version
```

Si vous avez juicer 0.4 depuis `edadma/tap`, retirez-le d'abord avec `brew uninstall juicer`.

## Le paquet d'une version

Chaque [version](https://github.com/sysl-lang/juicer/releases) a un paquet par système : `macos-arm64`, pour macOS 15 et suivants, et `linux-arm64`, pour Ubuntu 24.04, Debian 13 et les autres systèmes du même âge ou plus récents. Il contient le programme, les thèmes et les licences, disposés pour aller dans `/usr/local`.

Sous Ubuntu ou Debian :

```bash
sudo apt-get install libavif16 liblcms2-2 libonig5 libuv1t64 libwebp7 libyaml-0-2
curl -fsSL https://github.com/sysl-lang/juicer/releases/download/v0.5.0/juicer-0.5.0-linux-arm64.tar.gz |
  sudo tar -xz -C /usr/local --strip-components=1
```

Ce sont les bibliothèques auxquelles juicer est lié : libavif, Little CMS, Oniguruma, libuv, libwebp et libyaml. Le paquet pour macOS les cherche là où Homebrew les place ; la formule y est donc plus simple.

`SHA256SUMS`, à côté des paquets, contient leurs sommes de contrôle.

## Depuis les sources

La compilation demande [sysl](https://sysl.sh/) 0.22 ou plus récent, clang, et les mêmes bibliothèques avec leurs en-têtes. Sous macOS :

```bash
brew install sysl-lang/tap/sysl libavif libuv libyaml little-cms2 oniguruma webp
```

Sous Ubuntu ou Debian, les bibliothèques sont `libavif-dev liblcms2-dev libonig-dev libuv1-dev libwebp-dev libyaml-dev`. Ensuite :

```bash
git clone https://github.com/sysl-lang/juicer.git
cd juicer
sysl build .
```

Cela laisse le programme, `juicer`, dans le dépôt.

Il n'y a pas encore de paquet pour Linux sur x86-64, ni de sysl pour en construire un.

## Ajouter un thème

Les thèmes d'un site sont dans son propre répertoire `themes/`, pour qu'il soit construit partout avec les mêmes. Les [thèmes officiels](/fr/themes/) sont livrés avec juicer, dans `share/juicer/themes`. Copiez celui que vous voulez, et `juicercommon`, que tous partagent :

```bash
mkdir -p themes
cp -R "$(brew --prefix juicer)"/share/juicer/themes/{juicercommon,juicerdocs} themes/
```

Avec le paquet dans `/usr/local`, ils sont dans `/usr/local/share/juicer/themes`. Nommez ensuite le thème dans `site.toml` :

```toml
theme = "juicerdocs"
```

[`juicer theme add`](/fr/reference/cli/#theme-add) va plutôt chercher un thème dans un dépôt git, et `juicer theme upgrade` l'y reprend plus tard :

```bash
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicercommon --ref v0.5.0
juicer theme add https://github.com/sysl-lang/juicer.git --subdir themes/juicerdocs --ref v0.5.0
```

## Autres programmes

juicer lance ceux-ci si un site en a besoin, et construit tout autre site sans eux :

| Programme | Pour |
|---|---|
| `git` | `juicer theme add` et `juicer theme upgrade` |
| `sass`, `esbuild` | un site avec [`[assets]`](/fr/reference/config/#assets--pipeline-sass--esbuild) : `brew install dart-sass esbuild`, ou `npm install -g sass esbuild` |

Ensuite : [construisez un petit site](/fr/getting-started/quickstart/).
