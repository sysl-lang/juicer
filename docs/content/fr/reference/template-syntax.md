---
title: Syntaxe de gabarit
summary: Aide-mémoire squiggly — les gestes que vous utiliserez sur chaque page.
weight: 40
---

Squiggly est le langage de gabarit qu'utilise juicer. Il ressemble aux gabarits Go. Cette page est l'aide-mémoire pratique ; la [référence squiggly complète](https://github.com/sysl-lang/squiggly) couvre tout le reste.

## Substitution

```squiggly
{{ .name }}              value at .name in the data context
{{ .page.title }}        nested
{{ .args[0] }}           list element by index (in shortcodes)
```

## Fonctions intégrées

Juicer ajoute quelques fonctions propres au projet aux valeurs par défaut de
squiggly. Appelez-les comme des expressions :

| Fonction                    | Quoi |
|-----------------------------|------|
| `{{ relURL '/path' }}`      | URL relative au site (préfixe `baseURL.path` ajouté si non trivial) |
| `{{ absURL '/path' }}`      | URL absolue (`baseURL.base + relURL`) |
| `{{ relLangURL lang '/path' }}` | Comme `relURL`, mais préfixé du segment d'URL de `lang` (le `relLangURL` de Hugo) — voir [i18n](/fr/concepts/i18n/) |
| `{{ absLangURL lang '/path' }}` | Comme `absURL`, mais préfixé du segment d'URL de `lang` |
| `{{ markdownify s }}`       | Rend une chaîne markdown en HTML |
| `{{ inlinify s }}`          | Rend une chaîne markdown en HTML qui tient dans une ligne, comme un résumé dans un `<span>` (voir ci-dessous) |
| `{{ unlink html }}`         | Remplace chaque lien d'un HTML par son texte, pour une carte qui est elle-même un lien |
| `{{ plainify s }}`          | Les mots d'une chaîne markdown, sans son balisage ; passez-les par `htmlEscape` dans du HTML |
| `{{ emojify s }}`           | Remplace `:smile:` etc. par l'émoji Unicode |
| `{{ durationLong s }}`      | Une durée pour les lecteurs, à partir de `PT1H5M30S`, de `1:05:30` ou de secondes : `1 h 5 min`, `42 min`, ou `30 s` si elle est de moins d'une minute. Tout autre texte reste tel quel |
| `{{ durationISO s }}`       | La même durée en ISO 8601, comme `PT1H5M30S`, pour les données structurées ; vide pour tout autre texte |
| `{{ i18n lang 'key' }}`     | Recherche une chaîne i18n (retombe sur la langue par défaut puis sur la clé littérale) |
| `{{ ogTags .page }}`        | Émet les balises `<meta>` de carte OpenGraph + Twitter pour un enregistrement de page |
| `{{ imageDims '/path' }}`   | Lit les dimensions en pixels d'une image sur le disque ; renvoie `{width, height}` ou une carte vide (voir ci-dessous) |
| `{{ imageVariants '/path' }}` | Génère des variantes redimensionnées + reformatées d'une image ; renvoie `{original, originalWidth, originalHeight, variants}` (voir ci-dessous) |
| `{{ srcset '/path' 'fmt' }}`  | En une ligne : construit le corps `srcset` séparé par des virgules pour un format de variante (voir ci-dessous) |

### `inlinify`, `unlink` et `plainify`

Un résumé est du markdown, et peut contenir du HTML. Là où une page montre
le sien, `markdownify` lui donne des paragraphes. Dans une liste il doit
tenir dans une ligne, et dans une carte qui est un lien il ne doit pas
contenir d'autre lien :

```squiggly
{{ for p <- .page.pages }}
  <li><a href="{{ p.url }}">{{ p.title }}</a> <span>{{ inlinify p.summary }}</span></li>
{{ end }}

<a class="card" href="{{ s.url }}">{{ unlink (inlinify s.summary) }}</a>

<meta name="description" content="{{ htmlEscape (plainify .page.summary) }}">
```

`inlinify` rend le code, l'emphase, le texte barré, les liens et les
images, et garde le HTML en ligne. Les paragraphes sont joints par une
espace, et une ligne qui commence par `#`, `-` ou `1.` est du texte. Les
guillemets, `:smile:` et les adresses nues restent tels qu'ils sont écrits.

### `imageDims`

Lit l'en-tête d'une image sur le disque et renvoie une carte avec `width` et
`height` (entiers en pixels). Utile pour émettre `<img width=... height=...>` afin
que le navigateur puisse réserver l'espace avant l'arrivée des octets — élimine le
décalage de mise en page cumulatif.

```squiggly
{{ d := imageDims '/img/hero.jpg' }}
{{ if d.width }}
  <img src="/img/hero.jpg" width="{{ d.width }}" height="{{ d.height }}" alt="" />
{{ else }}
  <img src="/img/hero.jpg" alt="" />
{{ end }}
```

Un nom nu (`hero.jpg`) est cherché d'abord à côté de la page. Tout chemin est
ensuite cherché parmi ce que le site publie, ses propres fichiers et ceux de ses
thèmes, et enfin depuis le haut du répertoire du site. Les URL absolues (`http://…`)
ne sont pas récupérées.

Renvoie une carte vide quand le fichier est manquant, illisible, ou dans un format
que l'analyseur d'en-tête ne comprend pas. Formats reconnus :
**PNG, JPEG (de base + progressif), GIF87a/89a, WebP** (VP8 / VP8L / VP8X) et
**AVIF**.

Cache par construction : chaque chemin unique est lu une fois même si un shortcode
se déclenche sur des centaines de pages.

### `imageVariants` et `srcset`

Génération optionnelle de variantes d'image au moment de la construction. Avec un
bloc `[images]` dans `site.toml`, juicer redimensionne et reformate les images
source en un jeu de variantes prêt pour `<picture>` :

```toml
[images]
enabled  = true
widths   = [320, 640, 960, 1280]
formats  = ["webp", "original"]   # most-modern first; original is a passthrough
quality  = 80
cacheDir = "juicer-images"
```

`imageVariants` renvoie la forme structurée complète — utile quand un thème émet son
propre balisage `<picture>` :

```squiggly
{{ v := imageVariants '/img/hero.jpg' }}
{{ if v.variants }}
  <picture>
    {{ for src <- v.variants }}
      {{ if src.mime and src.format != 'original' }}
        <source srcset="{{ src.url }} {{ src.width }}w" type="{{ src.mime }}" />
      {{ end }}
    {{ end }}
    <img src="{{ v.original }}" width="{{ v.originalWidth }}" height="{{ v.originalHeight }}" alt="" />
  </picture>
{{ else }}
  <img src="{{ v.original }}" alt="" />
{{ end }}
```

Carte renvoyée :

| Clé              | Type   | Quoi |
|------------------|--------|------|
| `original`       | string | URL de l'original transmis tel quel (absolu au site) |
| `originalWidth`  | int    | Largeur en pixels de la source (`0` si inconnue) |
| `originalHeight` | int    | Hauteur en pixels de la source (`0` si inconnue) |
| `variants`       | list   | Un `{width, format, url, mime}` par variante générée |

`srcset` est un raccourci en une ligne pour le cas courant où un layout veut déposer
la liste de variantes directement dans un attribut `<img srcset=...>` pour un seul
format :

```squiggly
<img src="/img/hero.jpg"
     srcset="{{ srcset '/img/hero.jpg' 'webp' }}"
     sizes="(min-width: 800px) 50vw, 100vw"
     alt="" />
```

Renvoie `""` quand le format demandé n'est pas dans `[images].formats`, que la
source ne peut être résolue, ou que les variantes n'ont pas été générées
(fonctionnalité désactivée, image GIF ou SVG, etc.).

**Cache et encodeur.** Chaque nom de fichier généré intègre un hachage FNV-1a 64
bits des octets source (`hero-640w.<hash>.webp`), donc relancer la construction sur
une image inchangée ne refait rien et éditer l'image remplace chaque variante d'un
coup.

Les largeurs au-dessus de la propre largeur de la source sont abandonnées (pas
d'agrandissement) ; la largeur exacte de la source est toujours incluse pour que le
`<img>` de repli puisse pointer vers une variante de même taille. L'emplacement
`original` à la largeur source est une copie d'octets 1:1 plutôt qu'un aller-retour
par l'encodeur — garde le temps de construction raisonnable sur les sites chargés en
photos et préserve les octets source exactement.

## Conditions

```squiggly
{{ if .page.summaryGiven }}
  <p class="lead">{{ inlinify .page.summary }}</p>
{{ end }}

{{ if .page.draft }}
  <span class="badge">Draft</span>
{{ else }}
  <span class="badge">Published</span>
{{ end }}
```

`if` est vrai sur les chaînes non vides, les nombres non nuls, les listes/cartes non vides, et `true`. `null` / vide / `false` / `0` sont faux.

Opérateurs logiques : `and`, `or`, préfixe `not`.

```squiggly
{{ if .page.prev or .page.next }}
  <nav>...</nav>
{{ end }}
```

## Boucles

```squiggly
{{ for p <- .section.pages }}
  <li><a href="{{ p.url }}">{{ p.title }}</a></li>
{{ end }}

{{ for k, v <- .page }}
  {{ k }}: {{ v }}
{{ end }}
```

## Partials

```squiggly
{{ partial 'topbar' . }}              call partials/topbar.html with the current data
{{ partial 'page-toc' .page }}        with a different data context
```

## Defines et blocs

```squiggly
{{ define main }}
  <article>{{ .content }}</article>
{{ end }}

{{ block main . }}{{ .content }}{{ end }}    fallback content if main isn't defined
```

`define` est au niveau instruction (aucune sortie). `block <name> <data>` recherche le bloc nommé, l'appelle avec `<data>` comme contexte, et retombe sur son gabarit interne si le bloc n'est pas défini.

## Filtres intégrés

La plupart des builtins squiggly fonctionnent soit comme fonction, soit comme cible de tube :

```squiggly
{{ trim .page.summary }}
{{ .page.summary | trim }}
{{ .name | upper }}
{{ .x | replace 'foo' 'bar' }}
```

Les utiles :

| Builtin | Quoi |
|---------|------|
| `length` | Longueur d'une liste / chaîne |
| `head`  | Premier élément d'une liste |
| `tail`  | Tout sauf le premier |
| `trim`  | Élague les espaces |
| `upper` / `lower` | Casse |
| `replace 'a' 'b'` | Substitution de chaîne |
| `split 'sep'` | Découpe de chaîne |
| `join 'sep'` | Jointure de liste |

## Commentaires

```squiggly
{{ // squiggly's not too noisy in templates }}
```

## Portée à l'intérieur des boucles

À l'intérieur d'un bloc `{{ for x <- coll }}`, `.foo` se résout contre l'**élément
itéré courant**, pas le contexte de page externe. Utilisez `$.foo` pour remonter
jusqu'à la racine de données de premier niveau :

```squiggly
{{ for p <- .section.pages }}
  <li>
    <a href="{{ p.url }}">{{ p.title }}</a>
    {{ if p.url = $.page.url }}<span>(this page)</span>{{ end }}
  </li>
{{ end }}
```

Un piège courant : écrire `{{ .site.title }}` à l'intérieur d'une boucle et ne rien
obtenir. Utilisez `{{ $.site.title }}` — `.site` n'existe pas sur l'élément itéré.
