---
title: Frontmatter
summary: Chaque clé YAML que juicer (et les thèmes fournis) lisent dans le frontmatter d'une page.
weight: 25
---

Le bloc YAML en tête de chaque fichier de contenu. Juicer lit un
ensemble fixe de clés ; tout le reste est transmis aux gabarits comme
`.page.<key>`. Cette page catalogue les clés de **niveau moteur** (lues
par juicer lui-même) et pointe vers les clés propres aux thèmes (lues
par un thème fourni chacune, documentées sous la section de ce thème).

```markdown
---
title: Hello, World
date: 2024-03-12
tags: [intro, meta]
summary: A short description used in list pages and OpenGraph tags.
draft: false
---

The body of the page goes here.
```

## Clés de niveau moteur

Celles-ci sont lues par juicer lui-même.

### Identité de page

| Clé      | Type     | Quoi |
|----------|----------|------|
| `title`  | `String` | Titre de page. Écrivez-en un sur chaque page : sans lui, `.page.title` est absent. Les flux prennent alors le nom du fichier. |
| `summary`| `String` | Résumé de page explicite. Auto-dérivé d'un marqueur `<!--more-->` ou du premier paragraphe (plafonné à 30 mots) quand absent. |
| `layout` | `String` | Supplante le layout par défaut. Pour une page unique, `file` est le défaut ; pour `_index.md`, `folder`. Définir `layout: home` (etc.) rend la page par `_default/home.html` à la place. Un layout qui n'existe pas arrête la construction. |
| `headingShift` | `Int` | De combien les titres Markdown de la page sont descendus, à la place du `headingShift` du site : un nombre entier de -5 à 5. |

### Publication et visibilité

| Clé      | Type                          | Quoi |
|----------|-------------------------------|------|
| `date`   | chaîne ISO-8601 ou date YAML  | Date de publication. Trois formes d'entrée reconnues : `2024-03-12T10:30:00Z` (avec décalage), `2024-03-12T10:30:00` (locale, supposée UTC), `2024-03-12` (date seule, minuit UTC). Toute autre valeur donne un avertissement, et la page n'a pas de date. |
| `draft`  | `Boolean`                     | Quand `true`, la page est exclue de la construction à moins que `--drafts` ne soit passé. Les brouillons sont invisibles à la TDM, au sitemap, à l'index de recherche et aux listings de section. Elle doit valoir `true` ou `false`, sans guillemets ; toute autre valeur est une erreur. |
| `noindex` | `Boolean`                    | Quand `true`, la page est laissée hors du sitemap, et les thèmes fournis demandent aux moteurs de recherche de ne pas la répertorier. Elle doit valoir `true` ou `false`, comme `draft`. |
| `static` | `Boolean`                     | Marque une page comme **non-article** même si elle réside dans une section de style articles. Exclue de `.site.posts`, `.site.pagesByYear` et des pages de `dateArchives`. Les archives de ses mots-clés et de ses auteurs la listent quand même. Utilisée pour les pages à-propos/colophon/contact d'un blogue. |

```yaml
---
title: Big announcement
date: 2024-12-25T09:00:00Z
draft: false
---
```

```yaml
---
title: About this site
static: true
---
```

[= note =]
**La règle de `date` :** seules les pages avec un frontmatter `date:`
**explicite** sont incluses dans `.site.posts`, `.site.pagesByYear` et la
sortie de `dateArchives` (jamais les `_index.md` ni les pages
`static: true`), et elles seules ont une date dans les gabarits.
Là où les pages sont triées par date, celles qui n'en ont pas viennent en
dernier, selon leur chemin. La date de modification d'un fichier ne sert
qu'à `:year`, `:month` et `:day` dans un modèle de permalien.
[= /note =]

### Taxonomie

| Clé          | Type                       | Quoi |
|--------------|----------------------------|------|
| `tags`       | `String` ou `[String]`     | Mots-clés de l'article. Une simple chaîne est auto-enveloppée en une liste à un élément. Génère des pages d'archive `/tags/<slug>/` (conditionné par l'existence d'un layout `tag-page.html`). |
| `categories` | `String` ou `[String]`     | Un second axe de taxonomie. Même slugification et même motif d'archive mais à `/categories/<slug>/`. Utilisez l'un, l'autre, ou les deux. |

```yaml
---
title: Functional programming in Scala 3
tags: [scala, functional, language]
categories: tutorials
---
```

Slugification : minuscules → repli ASCII (`café` → `cafe`) → suites de
caractères non alphanumériques → `-`. Ainsi `"Functional Programming"`
devient `functional-programming`.

### Ordonnancement

| Clé            | Type     | Quoi |
|----------------|----------|------|
| `weight`       | `Int`    | Position de tri explicite au sein d'une section. Les poids plus bas se trient en premier. Les pages sans poids viennent après les pages pondérées. |
| `sortBy`       | `String` | (sur le `_index.md` d'une section) Supplante le [`sortBy`](/fr/reference/template-data/#ordonnancement-des-pages) du site, l'ordre des pages de la section. L'un de `"date"`, `"title"`, `"weight"`. Il vaut pour cette section et non pour celles qu'elle contient, sauf s'il est dans `cascade`. |
| `paginate`     | `Int`    | (sur le `_index.md` d'une section) Supplante la taille de tranche `paginate` du site. |

### Auteurs

| Clé       | Type           | Quoi |
|-----------|----------------|------|
| `author`  | `String`       | ID d'auteur unique — référence un `id` dans `[[authors]]` de `site.toml`. Raccourci singulier pour `authors: [<id>]`. |
| `authors` | `[String]` ou `String` | IDs d'auteurs multiples ; elle l'emporte sur `author:`. Quand `author:` et `authors:` sont tous deux absents, `.page.author` vaut `null` et `.page.authors` est la liste vide. |

```yaml
---
title: A co-authored post
authors: [ed, alice]
---
```

Les IDs d'auteur qui ne correspondent à aucun `[[authors]].id` retombent
sur un enregistrement embryonnaire `{id: "<typo>"}` pour que les gabarits
n'échouent pas. Il n'y a pas d'archive pour un tel ID, et si le site a un
registre, la construction donne un avertissement.

### Séries

| Clé            | Type     | Quoi |
|----------------|----------|------|
| `series`       | `String` | Nom de série. Les pages avec la même valeur `series:` (sensible à la casse) forment un groupe ordonné. |
| `seriesOrder`  | `Int`    | Position au sein de la série. Les pages sans `seriesOrder` se trient par `date` croissant après les pages ordonnées, et celles sans date en dernier. |

```yaml
---
title: OS Internals, Part 1
series: OS Internals
seriesOrder: 1
---
```

### Alias (redirections)

| Clé       | Type                  | Quoi |
|-----------|-----------------------|------|
| `aliases` | `String` ou `[String]`| Anciennes URL qui doivent rediriger vers cette page. Chacune génère un talon HTML statique à l'ancienne URL avec un `<meta http-equiv="refresh">` vers l'URL canonique. |

```yaml
---
title: Setting up a Scala 3 project
aliases:
  - /old-blog-name/setting-up-scala/
  - /2023/setting-up/
---
```

Un alias est une adresse depuis le haut du site. `/old-url/`, `/old-url`
et `old-url` sont la même, écrite dans `old-url/index.html` ; un alias qui
se termine par `.html`, comme `/old.html`, est ce fichier. Un alias à
l'adresse d'une autre page est une erreur.

### Événements

Ces clés sont lues sur les pages de l'`eventsSection` (par défaut
`events`) — la section que juicer traite comme la source des événements de calendrier.

| Clé            | Type     | Quoi |
|----------------|----------|------|
| `recurring`    | `String` ou `Boolean` | `"weekly"`, ou `true`, pour un événement récurrent hebdomadaire. L'événement se déploie sur chaque jour de semaine correspondant dans `.site.calendar`. |
| `recurringDay` | `String` | Nom de jour (`"Monday"`, …, `"Sunday"`) pour la récurrence. Retombe sur le jour de la semaine de la date de début quand absent. |

```yaml
---
title: Tuesday Coffee
date: 2024-03-12T09:00:00
recurring: weekly
recurringDay: Tuesday
---
```

### Photos

| Clé      | Type                                | Quoi |
|----------|-------------------------------------|------|
| `photos` | `[String]` ou `[{src, caption?, alt?}]` | Photos de la page. Agrégées à l'échelle du site dans `.site.photos` (triées par date de page décroissante). |

```yaml
---
title: Picnic in the park
date: 2024-06-12
photos:
  - "/img/picnic-01.jpg"
  - { src: "/img/picnic-02.jpg", caption: "The pie table", alt: "A long folding table loaded with summer pies" }
---
```

### OpenGraph / cartes sociales

Celles-ci supplantent les valeurs par défaut que l'assistant de gabarit
`ogTags` calcule autrement à partir de `.page.title`, `.page.summary`,
`.page.image`, etc.

| Clé             | Type     | Quoi |
|-----------------|----------|------|
| `description`   | `String` | La description OpenGraph et Twitter quand il n'y a pas d'`ogDescription` ; utilisée avant `summary`. |
| `image`         | `String` | Image de page par défaut — utilisée par `og:image` et comme vignette de carte par les thèmes qui en montrent une. |
| `ogTitle`       | `String` | Supplante le titre de page dans les balises de carte OpenGraph et Twitter. |
| `ogDescription` | `String` | Supplante la description dans les balises de carte OpenGraph et Twitter. |
| `ogImage`       | `String` | Supplante l'image dans les balises de carte OpenGraph et Twitter. |

```yaml
---
title: A long, descriptive, SEO-targeted post title
summary: A long summary tuned for the page's own list rendering.
ogTitle: A short, punchy title for social cards
ogDescription: A different summary that fits in a card preview.
ogImage: /img/posts/short-title-card.png
---
```

### Calculées (non définies par vous)

Ces champs apparaissent sur `.page.<key>` dans les gabarits mais ne sont
pas lus depuis le frontmatter — ils sont définis par juicer pendant la
construction, par-dessus ce que la page a sous le même nom :

| Clé                  | Quoi |
|----------------------|------|
| `permalink`          | URL canonique absolue — `https://example.com/posts/the-post/`. |
| `relPermalink`       | URL relative au site — `/posts/the-post/` (le nom vient de Hugo). |
| `url`                | Identique à `relPermalink`. |
| `lang`               | La langue de la page, d'après son répertoire ; vide dans un site à une seule langue. |
| `dateISO`            | `2024-03-12T00:00:00Z` (seulement quand `date:` est défini). |
| `dateLong`           | `March 12, 2024` (seulement quand `date:` est défini). |
| `dateShort`          | `2024-03-12` (seulement quand `date:` est défini). |
| `slug`               | Radical d'URL (dernier segment de chemin). |
| `wordCount`          | Nombre de mots du corps rendu. |
| `readingTime`        | `ceil(wordCount / 200)` minutes, plancher 1 pour les pages non vides. |
| `isSection`          | `true` pour les pages `_index.md`. |
| `parent`, `ancestors`| L'enregistrement `_index` de la section, puis la chaîne racine → parent. |
| `next`, `prev`       | Les pages précédente et suivante dans l'ordre de lecture : l'index d'une section, ses pages, puis ses sous-sections, et ainsi de suite dans la section suivante. Dans une section avec `sortBy: date`, l'article plus récent et le plus ancien. |
| `pages`, `subsections`| (`_index.md` seulement) Enfants de la section. |
| `series` (bloc)      | `{name, pages, prev, next, index, total}` — peuplé quand la page déclare un `series:`. |

La référence complète de `.page`, incluant celles-ci, réside dans
[Données de gabarit → `.page`](/fr/reference/template-data/#page).

## Cascade — frontmatter hérité

Le `_index.md` d'une section peut déclarer une carte `cascade:` ; chaque clé à l'intérieur est héritée par chaque page descendante qui ne définit pas la même clé dans son propre frontmatter. Cela permet à une section d'établir des valeurs par défaut — auteur, layout, licence, drapeaux personnalisés — sans les répéter sur chaque page.

```yaml
# content/posts/_index.md
---
title: Posts
cascade:
  author: ed
  tone: editorial
  license: CC-BY
---
```

Chaque page sous `/posts/` a `ed` pour auteur, `.page.tone = "editorial"` et `.page.license = "CC-BY"`. Un article spécifique peut supplanter n'importe lequel d'entre eux :

```yaml
# content/posts/guest-piece.md
---
title: Guest piece
author: alice    # overrides the cascaded "ed"
---
```

### Règles de résolution

- **Le frontmatter propre à la page l'emporte** sur toute valeur de cascade.
- **Les ancêtres plus proches l'emportent** sur les ancêtres plus lointains. La cascade du `_index.md` racine est la plus faible ; la cascade d'une section profondément imbriquée supplante tout ce qui est au-dessus d'elle.
- **La cascade d'une section ne s'applique PAS à son propre `_index.md`.** La cascade déclare des valeurs par défaut pour les *descendants*, pas pour la page qui la déclare. Le `_index.md` propre à la section n'hérite que des cascades des sections au-dessus de lui.
- **Les sections héritent de la cascade des sections ancêtres.** Le `_index.md` d'une section imbriquée reprend les cascades de chaque section ancêtre, puis fusionne les siennes (les siennes l'emportent).
- **Une cascade absente / vide est sans effet.** Les pages sans aucune cascade dans leur chaîne d'ancêtres voient exactement le frontmatter qu'elles ont écrit.

### Ce qui peut être mis en cascade

Toute clé de frontmatter que le moteur ou un thème lit. Candidats utiles :

- `author` / `authors` — attribution à l'échelle de la section.
- `layout` — force chaque page d'une section par un gabarit spécifique (p. ex. `layout: project` à travers une section de portfolio).
- `tags` / `categories` — taxonomie à l'échelle de la section ; la liste propre à une page remplace celle qui est héritée.
- `noindex` — garder toute une section hors du sitemap et des moteurs de recherche. Comme `draft`, elle doit valoir `true` ou `false`, sans guillemets ; toute autre valeur est une erreur.
- Clés personnalisées consommées par votre thème — `tone`, `region`, `license`, …

Moins utile (mais légal) à mettre en cascade : `date`, `title`, `summary` — celles-ci sont intrinsèquement par page et bénéficient rarement d'un défaut. Il n'y a aucune contrainte ; la cascade est un mécanisme général et l'auteur est responsable de choisir des clés qui ont du sens à hériter.

## Frontmatter propre au thème

Les thèmes fournis reconnaissent leurs propres clés de frontmatter par-dessus
la surface du moteur. Celles-ci sont documentées par thème :

| Thème                | Ce qu'il lit en plus |
|----------------------|----------------------|
| [juicerblog](/themes/juicerblog/configuration/#per-page-frontmatter) | `static`, `layout: home`/`archive`, `series` |
| [juicerstudy](/themes/juicerstudy/configuration/#per-page-frontmatter) | `toc`, `summary` (comme amorce), `minutes`, `splash`, `heroTitle`, `heroHighlight`, `heroSuffix`, `heroImage`, `heroImageAlt`, `heroImageCaption` |
| [juicerlanding](/themes/juicerlanding/configuration/#per-page-frontmatter) | `layout: home`, `summary` (comme sous-titre) |
| [juicerportfolio](/themes/juicerportfolio/configuration/#per-project-frontmatter) | `layout: project`, `year`, `tagline`, `role`, `client`, `tools`, `category`, `hero`, `heroAlt`, `caption`, `gallery`, `link` |
| [juicerdocs](/fr/themes/juicerdocs/configuration/) | `editURL`, `splash`, `heroTitle`, `heroHighlight`, `heroSuffix` |
| [juicerapi](/themes/juicerapi/configuration/#page-frontmatter) | `layout: api-index`/`api-module`, `module`, `version`, `package`, `coordinate`, `requires`, `since` |
| [juicercafe](/themes/juicercafe/configuration/#per-page-frontmatter) | `layout: menu`/`menu-section`/`event`/`event-list`/`album`/`photo-album`/`working`, `items`, `eventTime`, `eventLocation` |
| [juicerchurch](/themes/juicerchurch/configuration/#per-page-frontmatter) | `layout: sermon`/`sermon-archive`/`ministry`/`calendar`/`event`/`event-list`/`album`/`photo-album`, `scripture`, `audioURL`, `audioDuration`, `videoURL`, `videoDuration`, `eventTime`, `eventLocation`, `leader`, `meets`, `contact` |
| [juicercook](/themes/juicercook/configuration/#per-recipe-frontmatter) | `servings`, `prepTime`, `cookTime`, `totalTime`, `imageAlt`, `category`, `cuisine`, `ingredients`, `instructions` |
| [juicergallery](/themes/juicergallery/configuration/#per-page-frontmatter-gallery-sections) | `cover`, `coverAlt` |
| [juicerpodcast](/themes/juicerpodcast/configuration/#per-episode-frontmatter) | `audio`, `audioType`, `audioLength`, `duration`, `guest`, `imageAlt`, `links`, `transcript` |
| [juicerwiki](/themes/juicerwiki/configuration/#per-note-frontmatter) | Clés de niveau moteur seulement |

## Toute autre clé

Tout ce que vous écrivez dans le frontmatter que juicer ne lit pas est
exposé sur `.page.<key>` pour usage dans les gabarits. Ainsi ajouter un
champ personnalisé est simplement une question de l'écrire :

```yaml
---
title: Cherry pie
yield: 8 servings
prepTime: 45 min
cookTime: 1 h 10 min
---
```

```squiggly
<dl>
  <dt>Yield</dt><dd>{{ .page.yield }}</dd>
  <dt>Prep time</dt><dd>{{ .page.prepTime }}</dd>
  <dt>Cook time</dt><dd>{{ .page.cookTime }}</dd>
</dl>
```
