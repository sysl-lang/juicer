---
title: Site de démonstration
summary: Ce site (juicer.build) EST la démo de juicerdocs — chaque page que vous lisez est rendue avec le thème.
weight: 20
---

Contrairement aux autres thèmes fournis — chacun ayant son propre site de
démonstration sous `docs/demos/<theme>/` que le pipeline de déploiement construit
dans `/themes/<theme>/demo/` — **juicerdocs n'a pas de source de démo distincte.** Ce
site, [juicer.build](/fr/), est construit avec juicerdocs. Chaque page que vous lisez
est le thème en direct.

## Ce que ce site démontre

Le thème juicerdocs se rendant contre du contenu réel — des dizaines de pages
markdown en deux langues, des sections imbriquées, des shortcodes, la recherche
adossée à `/search.json`, la TDM « Sur cette page » du rail droit, la superposition
de barre latérale mobile, le mode clair + sombre piloté par la bascule de la barre
supérieure, la coloration syntaxique faite à la construction du site.

[← Retour à la page d'accueil](/fr/) et parcourez la documentation pour voir chaque
fonctionnalité de juicerdocs en contexte. Ou, si vous voulez une visite rapide :

- **[Traitement de héros + grille de cartes de fonctionnalités](/fr/)** — la page d'accueil.
- **[Navigation latérale à profondeur d'imbrication arbitraire](/fr/themes/)** — la
  section Thèmes livre trois niveaux (Thèmes → juicerdocs →
  Configuration) et le partial récursif en prend en charge davantage.
- **[TDM du rail droit](/fr/concepts/blogging/)** — chaque page qui a des titres
  obtient le rail « Sur cette page » à auto-surbrillance.
- **[Blocs de code avec boutons de copie + pastilles de langage](/fr/getting-started/quickstart/)** —
  le bouton « Copier » affiche brièvement « Copié ! » en cas de succès.
- **[Shortcodes en usage](/fr/reference/shortcodes/)** — la page de catalogue montre
  la plupart des shortcodes rendus à côté de leur source.

## L'utiliser comme modèle

La source de juicer.build réside à `docs/` dans le [dépôt
juicer](https://github.com/sysl-lang/juicer), avec les thèmes à côté. La forme :

```
docs/
├── site.toml             # site config
├── content/              # this entire docs tree, a directory for each language
└── demos/                # per-theme demo sources (built separately)
themes/
├── juicercommon/         # what the themes share
└── juicerdocs/           # the theme itself
```

Retirez l'arborescence `content/` existante, remplacez-la par la vôtre, et pointez
`[juicerdocs] logo` vers votre logotype. `themeDir` dans `site.toml` dit où sont les
thèmes, et `languages` quels répertoires a `content/`. La référence
[Configuration](/fr/themes/juicerdocs/configuration/) compagnon catalogue chaque clé site.toml, jeton
de palette et bouton de frontmatter par page que le thème lit.
