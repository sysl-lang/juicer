---
title: Configuration
summary: Chaque clé de configuration de site que le thème juicerdocs lit, avec les valeurs par défaut.
weight: 10
---

juicerdocs lit sa configuration à deux endroits dans `site.toml` :

- Un petit ensemble de **clés de site de premier niveau** (comme le titre du site, que juicer lui-même utilise aussi, et le drapeau `showCopyright`).
- Une **table `[juicerdocs]`** dotée d'un espace de noms pour les boutons propres au thème — logo, couleurs de marque, surcharges du mode sombre, polices et tailles.

Tout ce que vous ne définissez pas garde les valeurs par défaut du thème. Les thèmes peuvent lire depuis n'importe quel espace de noms TOML ; juicerdocs utilise `[juicerdocs]` pour ne pas entrer en collision avec les clés que d'autres thèmes pourraient vouloir.

## Exemple rapide

```toml
title           = "My Project"
author          = "Acme Inc."
baseURL         = "https://docs.acme.example/"

theme           = "juicerdocs"
headingShift    = 0
showCopyright   = true

[juicerdocs]
logo            = "/acme-logo.png"
brand           = "#3b82f6"        # blue-500
brandStrong     = "#2563eb"        # blue-600
brandSoft       = "#dbeafe"        # blue-100
accent          = "#0891b2"        # cyan-600
leaf            = "#10b981"        # emerald-500

# Dark-mode colors (without one, dark mode has a lighter shade of the light color)
brandDark       = "#60a5fa"
brandStrongDark = "#93c5fd"
brandSoftDark   = "rgb(59 130 246 / .12)"
accentDark      = "#22d3ee"
leafDark        = "#34d399"
```

## Clés de premier niveau (lues par juicerdocs)

| Clé             | Type    | Défaut       | Ce qu'elle fait |
|-----------------|---------|--------------|-----------------|
| `title`         | string  | `"Untitled"` | Logotype dans la barre supérieure ; apparaît dans les balises `<title>` |
| `author`        | string  | `"Unnamed"`  | Copyright du pied de page (seulement quand `showCopyright = true`) |
| `baseURL`       | string  | `"http://localhost:8080"` | Utilisé pour les permaliens absolus, le sitemap, OpenGraph |
| `theme`         | string  | (requis)     | Mettez ceci à `"juicerdocs"` pour activer le thème |
| `headingShift`  | int     | `2`          | La disposition juicerdocs fournit déjà un `<h1>{{ .page.title }}</h1>` externe, donc mettez ceci à `0` pour que le markdown `## Foo` se rende comme `<h2>` (la convention naturelle des auteurs de documentation) |
| `showCopyright` | bool    | `false`      | Quand vrai, le pied de page rend une ligne `© {{ .site.author }}` à côté de l'attribution « Conçu avec Juicer » |
| `hideJuicerCredit` | bool | `false`      | Quand vrai, le pied de page omet cette attribution |
| `description`   | string  | (aucun)      | Méta description d'une page sans résumé, et description du site dans les données structurées |
| `favicon`       | string  | (aucun)      | Chemin du favicon. Sans lui, le logo sert de favicon |
| `repoURL`       | string  | (aucun)      | Adresse du dépôt : un bouton GitHub dans la barre supérieure et un bouton « Star sur GitHub » sur la page d'accueil |
| `customCSS`     | array   | (aucun)      | Vos propres feuilles de style, chargées après celle du thème, dans l'ordre donné |

## Clés `[juicerdocs]`

### Logo

| Clé                | Type   | Défaut             | Quoi |
|--------------------|--------|--------------------|------|
| `juicerdocs.logo`  | string | (aucun)            | Chemin (relatif à la racine de votre site) de l'image de logo. Déposez votre fichier dans `<src>/static/` et pointez ceci dessus. Utilisé dans la barre supérieure, le héros de la page d'accueil, la page 404, et comme favicon à moins que le site ne définisse `favicon`. |
| `juicerdocs.icon`  | string | (aucun)            | Chemin d'une image pour la seule barre supérieure, à la place du logo — pour un logo qui contient le nom du projet, que la barre supérieure écrit déjà à côté de l'image. |

Sans logo, ces endroits n'ont pas d'image. Le thème apporte le logo de juicer lui-même à `/juicer-logo.png`, qui suffit pour essayer le réglage.

### Appel à l'action du héros

| Clé                       | Type | Défaut  | Quoi |
|---------------------------|------|---------|------|
| `juicerdocs.getStarted`   | bool | `true`  | Le héros de la page d'accueil montre un bouton primaire « Commencer » liant à `/getting-started/`. Mettez-le à `false` pour un site qui n'a pas de section de démarrage. |
| `juicerdocs.version`      | string | (aucun) | Une ligne de petit texte au-dessus du titre du héros, comme `"v1.2.0"`. |

Le héros montre aussi un bouton secondaire « Star sur GitHub » quand le `repoURL` de premier niveau est défini (voir [Référence de thématisation → Clés d'habillage à l'échelle du site](/fr/reference/theming/#clés-dhabillage-à-léchelle-du-site)). Quand les **deux** sont désactivés — `getStarted = false` et pas de `repoURL` — la rangée d'actions se replie entièrement et le héros se termine à son paragraphe de résumé (pas d'espace vide réservé).

Le titre et le paragraphe du héros sont ceux de la page d'accueil elle-même, dans le frontmatter de `content/_index.md` :

```yaml
---
title: Mon projet
heroTitle: La documentation de
heroHighlight: mon projet
heroSuffix: " !"
summary: Une phrase sous le titre. Elle peut contenir du **Markdown**.
---
```

| Champ           | Défaut  | Rôle |
|-----------------|---------|------|
| `heroTitle`     | (aucun) | Le titre du héros. Sans lui, le héros montre le `title` de la page, et les deux champs suivants sont sans effet |
| `heroHighlight` | (aucun) | Les mots qui le suivent, dans le dégradé de `brand` à `accent` |
| `heroSuffix`    | `"."`   | Ce qui suit les mots mis en valeur |
| `splash`        | `true` sur la page d'accueil, `false` ailleurs | Une page plus large, sans barre latérale, ni TDM de la page, ni fil d'Ariane, ni liens précédent / suivant. Toute page peut le définir, et la page d'accueil peut le désactiver |

### Barre latérale

| Clé                       | Type | Défaut  | Rôle |
|---------------------------|------|---------|------|
| `juicerdocs.sidebarOpen`  | bool | `false` | À true, toutes les sections de la barre latérale sont ouvertes au départ. Par défaut, seules le sont celles qui mènent à la page courante. |

La barre latérale suit l'arborescence du contenu, ou le tableau `nav` quand `site.toml` en définit un. Un libellé de `nav` ouvre un groupe qui contient les pages qui le suivent. Une page qu'une règle `[permalinks]` a déplacée vers une autre URL est affichée avec cette URL.

Le lecteur ouvre ou replie une section avec le bouton placé à côté de son nom, et ce choix dure autant que l'onglet du navigateur. Sans JavaScript, toutes les sections sont ouvertes.

### Lien de modification

| Clé                  | Type   | Défaut | Rôle |
|----------------------|--------|--------|------|
| `juicerdocs.editURL` | chaîne | (vide) | L'adresse web du répertoire de contenu dans l'éditeur du dépôt. Quand elle est définie, chaque page sauf l'accueil se termine par un lien « Modifier cette page ». |

```toml
[juicerdocs]
editURL = "https://github.com/acme/project/edit/main/docs/content/"
```

Le chemin du fichier sous `contentDir` y est ajouté. Le nom du fichier est déduit de la dernière partie de l'URL de la page : donnez donc à une page sa propre adresse complète avec `editURL` dans le frontmatter là où les deux diffèrent : une règle `[permalinks]` qui utilise `:title`, un numéro que `stripPrefix` retire du nom, une espace dans ce nom, une page qui est l'`index.md` de son propre répertoire, ou un fichier qui ne se termine pas par `.md`. `editURL: false` retire le lien, par exemple pour une page générée.

### Couleurs de marque (mode clair)

| Clé                          | Type   | Défaut      | Quoi |
|------------------------------|--------|-------------|------|
| `juicerdocs.brand`           | color  | `#d61472`   | Couleur de marque primaire — liens, remplissages de boutons, bordures actives de la barre latérale, début du dégradé de héros |
| `juicerdocs.brandStrong`     | color  | `#a30d57`   | État de survol des boutons primaires, et texte sélectionné |
| `juicerdocs.brandSoft`       | color  | `#fce7f3`   | Teinte de marque douce — page courante et survol de la barre latérale, code en ligne, badges, icônes des cartes, fond du héros |
| `juicerdocs.accent`          | color  | `#6f1f9e`   | Accent secondaire — fin du dégradé de héros, et une teinte dans le fond du héros |
| `juicerdocs.leaf`            | color  | `#65a30d`   | « Vert de confirmation » — état « copié » du bouton de copie |

Toute expression de couleur CSS fonctionne : hex (`#...`), `rgb(...)`, `hsl(...)`, `oklch(...)`, `color-mix(...)`, couleurs nommées. Les valeurs sont déposées dans des déclarations `<style>`, donc tout ce que le CSS accepterait ici fonctionne.

### Couleurs de marque (surcharges du mode sombre)

| Clé                              | Type   | Défaut                        |
|----------------------------------|--------|-------------------------------|
| `juicerdocs.brandDark`           | color  | `#ec4899`                     |
| `juicerdocs.brandStrongDark`     | color  | `#f472b6`                     |
| `juicerdocs.brandSoftDark`       | color  | `rgba(236, 72, 153, 0.18)`    |
| `juicerdocs.accentDark`          | color  | `#c084fc`                     |
| `juicerdocs.leafDark`            | color  | `#a3e635`                     |

Celles-ci s'appliquent quand l'utilisateur bascule en mode sombre (ou que la page se charge avec la préférence système `prefers-color-scheme: dark`). Une couleur que vous ne définissez dans aucune des deux tables garde la valeur par défaut ci-dessus. Là où vous définissez une couleur claire sans sa couleur sombre, le mode sombre en a une [nuance plus claire](/fr/reference/theming/#le-mode-sombre-à-partir-des-couleurs-claires), et pour `brandSoft` un léger voile de sa teinte. Une page imprimée est en noir sur blanc, quoi que vous définissiez.

[= tip =]
**Choisir une palette.** Un point de départ pratique : choisissez une teinte de marque, puis dérivez `brandStrong` (≈10 % plus sombre), `brandSoft` (teinte très claire à ~95 % de luminosité), `brandDark` (≈10 % plus clair — le mode sombre veut plus de luminance), `brandStrongDark` (légèrement plus clair encore), `brandSoftDark` (superposition transparente à ~12 % d'alpha). Des outils comme [oklch.com](https://oklch.com/) et [coolors.co](https://coolors.co/) rendent cela rapide.
[= /tip =]

### Polices et tailles

| Clé                     | Type     | Défaut                  | Rôle |
|-------------------------|----------|-------------------------|------|
| `juicerdocs.fontSans`   | string   | `'Inter', -apple-system, …` | Tout le texte sauf le code |
| `juicerdocs.fontMono`   | string   | `'JetBrains Mono', ui-monospace, …` | Le code, les arborescences de fichiers, les touches, et la version du héros |
| `juicerdocs.contentMax` | longueur | `48rem`                 | Largeur maximale de la colonne de contenu. Une page splash a sa propre largeur |
| `juicerdocs.sidebarW`   | longueur | `16rem`                 | Largeur de la barre latérale |
| `juicerdocs.railW`      | longueur | `18rem`                 | Largeur du rail « Sur cette page » |
| `juicerdocs.radiusLg`   | longueur | `0.5rem`                | Coins des cartes, des boutons, des blocs repliés, des images et de la fenêtre de recherche |

Ces valeurs sont aussi du CSS. Le thème charge Inter et JetBrains Mono depuis Google Fonts ; une feuille de style sous `customCSS` peut charger une autre police.

### Mathématiques

| Clé               | Type | Défaut  | Rôle |
|-------------------|------|---------|------|
| `juicerdocs.math` | bool | `false` | Charge [KaTeX](https://katex.org/) depuis un CDN sur chaque page, qui compose les formules entre `$…$` et `$$…$$`. Sans lui, une page montre leur source TeX. |

## Icônes des cartes

La page d'accueil affiche une carte par section de premier niveau. Nommez une icône dans le `_index.md` de la section :

```yaml
---
title: Pour commencer
icon: rocket
---
```

Les noms sont `rocket`, `book`, `code`, `terminal`, `server`, `settings`, `shield`, `lock`, `key`, `package`, `puzzle`, `lightbulb`, `compass`, `help`, `chart`, `bolt`, `swap`, `list`, `globe`, `cloud`, `database`, `palette`, `layers`, `users` et `document`. Tout autre nom, ou l'absence de nom, donne une grille neutre. Pour ajouter les vôtres, remplacez `partials/card-icon.html`.

## Sessions de terminal

Utilisez le langage `console` pour un bloc qui montre des commandes et leur sortie. Son bouton de copie ne prend que les lignes commençant par `$ `, sans l'invite :

```console
$ juicer build \
    -s docs
$ ls _site
index.html
```

Une commande continue après une barre oblique inverse en fin de ligne, et sur les lignes commençant par l'invite `> ` du shell. Un bloc sans ligne `$ ` est copié en entier.

## Impression

Une page imprimée se réduit à son article et au pied de page, en noir sur blanc : ni navigation ni boutons, les parties repliées et les onglets tous affichés, et l'adresse après chaque lien externe. Le code garde 80 colonnes sur papier A4 et Letter.

## Où atterrissent les valeurs

Le partial `<head>` émet un bloc `<style>` après `juicerdocs.css` et vos `customCSS`, redéfinissant uniquement les variables que vous avez définies :

```css
:root:not([data-theme="dark"]) {
  --brand:        #3b82f6;   /* from juicerdocs.brand */
  --brand-strong: #2563eb;   /* from juicerdocs.brandStrong */
  /* ... */
}
:root[data-theme="dark"] {
  --brand:        #60a5fa;   /* from juicerdocs.brandDark */
  /* ... */
}
```

Tout ce qui n'est pas défini retombe sur les valeurs par défaut déclarées en tête de `juicerdocs.css`. Le thème bascule toujours entre clair et sombre via l'attribut `data-theme` sur `<html>`, défini par le script avant-peinture dans `<head>`.

## Au-delà de la configuration

Déposez un fichier au même chemin sous votre propre site pour supplanter quoi que ce soit dans le thème — c'est le motif ordinaire de [superposition de thème](/fr/concepts/themes/) :

| Vous voulez changer… | Supplantez à… |
|----------------------|---------------|
| La barre supérieure  | `<src>/partials/topbar.html` |
| Le balisage du pied de page | `<src>/partials/footer.html` |
| L'encadré « Note »   | `<src>/shortcodes/note.html` |
| La page 404          | `<src>/layouts/_default/404.html` |
| Du CSS personnalisé  | `<src>/static/site.css` (et inscrivez-le sous `customCSS` dans `site.toml`) |

Les fichiers du site l'emportent **toujours** sur les fichiers du thème, donc les surcharges sont une opération un-fichier-à-la-fois — pas besoin de forker le thème.

## SEO

Chaque thème juicer livre un partial SEO partagé (`partials/seo.html`) qui émet le bloc meta standard : description (avec repli au niveau du site), lien canonique, méta auteur, robots `noindex`, cartes OpenGraph + Twitter (via le builtin `ogTags`), découverte de flux Atom, et JSON-LD propre au thème. Le moteur écrit séparément `sitemap.xml` et `robots.txt`.

### Clés à l'échelle du site

```toml
description = "Reference and how-to docs for the juicer static site generator."
ogImage     = "/og/default.png"

robots   = true
noindex  = false                  # set true for staging/preview domains
disallow = ["/internal/"]
```

### Frontmatter par page

```yaml
---
title: Configuration reference
summary: A one-sentence dek for search results and OG cards.
image: /img/og/configuration.png
ogTitle: A snappier social headline
ogDescription: Tightened for socials
noindex: true   # excluded from sitemap, JSON-LD suppressed, <meta robots> emitted
---
```

### Données structurées émises

juicerdocs émet `TechArticle`, plus spécifique qu'`Article`, sur chaque page sauf la page d'accueil :

| Page | Schéma |
|------|--------|
| Section racine | `WebSite` |
| Toute autre page | `TechArticle` |
| Toute page avec ancêtres | `BreadcrumbList` (les moteurs de recherche peuvent s'en servir pour montrer la place de la page dans le site) |

`noindex: true` supprime TOUT le JSON-LD de cette page.

### Supplanter le partial SEO

Déposez un fichier à `<src>/partials/seo.html` (ou `seo-jsonld.html` pour seulement la partie données structurées). Les surcharges du site l'emportent sur la copie du thème.
