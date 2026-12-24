---
title: Thématisation
summary: Surcharges par site pour les couleurs, polices, dimensionnement et disposition d'un thème — sans forker le thème.
weight: 50
---

Les [thèmes fournis](/fr/themes/) sont conçus pour qu'un site
puisse les rehabiller et les réajuster sans toucher à la source du thème. Il y a
trois couches de surcharge — utilisez celle qui convient au changement que vous
voulez faire.

## Couche 1 — surcharges de palette et de jetons via `[juicerXxx]`

Chaque thème lit une table `[juicerXxx]` de `site.toml` (où `Xxx` est le nom du
thème) et émet un bloc `<style>` en ligne dans `<head>`. (juicerapi, bâti sur
juicerdocs, lit `[juicerdocs]`.) Les propriétés CSS
personnalisées sont supplantées pour la palette claire, pour la sombre
(`[data-theme="dark"]`) ou pour les deux. Le fichier CSS fourni est inchangé à travers chaque site qui utilise le
thème — seul le petit bloc en ligne diffère.

C'est la couche de thématisation la moins chère et la plus rapide — utilisez-la pour
les ajustements de couleur, les changements de police, l'élargissement de la colonne
de prose.

### Jetons de palette (tous les thèmes) {#jetons-de-palette-les-quatre-thèmes}

| Clé            | Variable CSS     | Quoi |
|----------------|------------------|------|
| `brand`        | `--brand`        | Couleur de marque primaire. Accents de héros, soulignements de liens, anneaux de focus. |
| `brandStrong`  | `--brand-strong` | Variante plus sombre pour le texte mis en valeur + les titres sur fond clair. |
| `brandSoft`    | `--brand-soft`   | Fond teinté pour les états actifs, badges, citations en exergue. |
| `accent`       | `--accent`       | Couleur d'accent secondaire (souvent chaude) pour les appels à l'action et les surbrillances. |
| `leaf`         | `--leaf`         | Couleur tertiaire « vivante / fraîche » — pastilles d'événement récurrent, états de succès. |

Chaque thème accepte les cinq, mais certains n'ont pas l'usage de l'un d'eux :
juicergallery ne montre qu'`accent` ; juicerlanding et juicerportfolio n'utilisent
pas `accent`, juicercook et juicerpodcast n'utilisent pas `brandSoft`, et de tous
ceux-là et de juicerwiki, seul juicerlanding utilise `leaf`. La page de chaque thème
donne ceux qu'il utilise.

Pour chaque jeton clair il y a une variante sombre : `brandDark`,
`brandStrongDark`, `brandSoftDark`, `accentDark`, `leafDark`. La palette sombre
sert tant que `<html>` porte `data-theme="dark"`, et jamais sur le papier.
`juicerblog`, `juicercafe` et `juicerchurch` restent clairs tant que leur table n'a
pas `darkMode = true`.

### Le texte dans les couleurs claires

Sur un écran clair, les bordures et les autres formes ont la couleur telle que vous la
définissez. Là où elle est celle d'un texte, ou le fond d'un texte clair, une couleur
trop pâle pour être lue devient une nuance plus foncée de la même teinte. Une couleur
déjà foncée reste telle quelle. Cela vaut pour :

| Thème                                    | Plus foncées dans le texte |
|------------------------------------------|----------------------------|
| juicercafe, juicerchurch, juicerblog     | `brand`, `brandStrong`, `accent`, `leaf` |
| juicerpodcast, juicercook                | `brand`, `brandStrong`, `accent` |
| juicerportfolio                          | `brand`, `brandStrong` |
| juicergallery                            | `accent` |

Les autres thèmes ont partout votre couleur : donnez-leur-en une qui se lit sur une
page claire.

Les nuances suivent la clé, et aussi une feuille de style à vous qui définit `--accent`.
Ce sont également des variables, `--brand-deep`, `--brand-strong-deep`, `--accent-deep`
et `--leaf-deep` ; pour avoir votre propre couleur dans le texte, quelle qu'elle soit,
définissez celles-ci :

```css
:root { --accent-deep: var(--accent); }
```

Le papier a les couleurs telles que vous les définissez, de même que les navigateurs
d'avant les couleurs relatives de CSS (Chrome 119, Safari 16.4, Firefox 128).

### Le mode sombre à partir des couleurs claires

Définissez `brand` seul, et le mode sombre en a une nuance plus claire, qui garde sa
teinte et se lit sur le fond sombre. Il en va de même pour les quatre autres :

| Vous définissez           | Le mode sombre a |
|---------------------------|------------------|
| `brand`, `accent`, `leaf` | la couleur à une clarté OKLCH d'au moins 0,78 |
| `brandStrong`             | la couleur à une clarté d'au moins 0,87 |
| `brandSoft`               | un léger voile de sa teinte, puisque c'est un fond |

Une couleur vive y perd un peu de sa force. Une couleur déjà claire reste telle
quelle.

En mode sombre, le texte des boutons de juicerlanding et de juicerpodcast est sombre
sur une couleur claire et blanc sur une couleur sombre, où que vous la définissiez.
Celui de la bande finale de juicerlanding y est toujours sombre : un `brandDark` ou un
`brandStrongDark` trop sombre pour lui est donc plus clair sur la bande.

Une clé en `Dark` prend la place de la nuance, et une règle `:root[data-theme="dark"]`
dans une feuille de style à vous aussi. Les navigateurs d'avant les couleurs
relatives de CSS (Chrome 119, Safari 16.4, Firefox 128) montrent la couleur sombre du
thème. Un jeton que vous ne définissez sous aucune des deux formes garde la valeur du
thème dans les deux modes.

Une page imprimée depuis le mode sombre a la palette claire. Mettez les règles sombres
d'une feuille de style à vous dans `@media screen { … }`, comme le font les thèmes,
sans quoi elles valent aussi pour le papier :

```css
@media screen {
  :root[data-theme="dark"] { --bg: #101418; }
}
```

### Jetons de typographie

| Clé         | Variable CSS    | Quoi |
|-------------|-----------------|------|
| `fontSans`  | `--font-sans`   | Pile sans-empattement du corps / de l'UI |
| `fontSerif` | `--font-serif`  | Pile à empattement (tous les thèmes sauf juicerdocs, juicerapi, juicerlanding et juicerpodcast, qui sont sans-empattement seulement) |
| `fontMono`  | `--font-mono`   | Pile code / à chasse fixe |

Passez une pile de polices CSS complète incluant les replis — p. ex.
`fontSans = "'Inter', system-ui, sans-serif"`.

### Jetons de dimensionnement

La surface de dimensionnement de l'habillage diffère par thème — chacun expose les
jetons qu'il utilise réellement.

Pour tous les thèmes sauf `juicerdocs`, `juicerapi` et `juicerstudy`
(`juicerwiki` n'utilise que `gutter`) :

| Clé        | Variable CSS    | Quoi |
|------------|-----------------|------|
| `measure`  | `--measure`     | Largeur max de la colonne de prose (défaut `38rem` dans juicerblog, juicercafe et juicerchurch ; `62ch` dans juicerportfolio, juicergallery, juicercook et juicerpodcast ; la largeur de la colonne de la page dans juicerlanding) |
| `gutter`   | `--gutter`      | Rembourrage externe autour des blocs de contenu |
| `radiusLg` | `--radius-lg`   | Grand rayon de bordure (cartes, panneaux de héros) |

Pour `juicerdocs` et `juicerstudy` :

| Clé          | Variable CSS     | Quoi |
|--------------|------------------|------|
| `contentMax` | `--content-max`  | Largeur max de la colonne de prose (défaut `48rem` ; juicerstudy `38rem`) |
| `sidebarW`   | `--sidebar-w`    | Largeur de la barre latérale gauche (défaut `16rem`) |
| `railW`      | `--rail-w`       | Largeur du rail de TDM droit (défaut `18rem`) |
| `radiusLg`   | `--radius-lg`    | Grand rayon de bordure |

### Exemple — réajuster discrètement juicercafe vers une palette sarcelle

```toml
[juicercafe]
brand           = "#0f766e"   # teal-700
brandStrong     = "#134e4a"   # teal-900
brandSoft       = "#ccfbf1"   # teal-100
accent          = "#7c3aed"   # violet-600
brandDark       = "#5eead4"   # teal-300 — lifted for dark bg
brandStrongDark = "#99f6e4"   # teal-200
brandSoftDark   = "rgba(94, 234, 212, 0.18)"
accentDark      = "#a78bfa"   # violet-400
fontSerif       = "'Source Serif 4', Georgia, serif"
measure         = "42rem"
```

## Couche 2 — `customCSS` : déposez votre propre feuille de style à côté du thème

Pour les surcharges qui ne tiennent pas dans une variable CSS (sélecteurs
personnalisés, nouvelles animations, widgets tiers), déposez une feuille de style
sous `static/site.css` (ou tout autre nom) et listez-la dans `site.toml` :

```toml
customCSS = ["site.css"]
```

Le partial `<head>` du thème émet chaque entrée comme un `<link rel="stylesheet">`
**après** le CSS du thème fourni, de sorte que tout ce qui est dans votre fichier
supplante tout ce qui est dans celui du thème. Le bloc `<style>` de la couche 1 vient
encore après : un jeton défini aux deux endroits a la valeur de `[juicerXxx]`. Les
entrées multiples se chargent dans l'ordre listé :

```toml
customCSS = ["fonts.css", "branding.css", "site.css"]
```

C'est la bonne couche pour :

- Charger un bloc `@font-face` pour une police personnalisée (puis pointer
  `[juicerXxx] fontSerif` dessus).
- Ajouter des widgets entièrement nouveaux que le thème ne livre pas.
- Du CSS de fournisseur / tiers (Mermaid, habillage KaTeX, etc.) qui doit se charger
  sur chaque page.

Les fichiers référencés par `customCSS` sont toujours du contenu `static/` du site ;
ils sont copiés tels quels pendant la construction.

## Couche 3 — remplacer un fichier de thème purement et simplement

Quand un site place un fichier dans `static/` avec le même chemin qu'un que le thème
livre, la **copie du site l'emporte** pendant la construction. Ainsi un site peut
livrer son propre `static/juicercafe.css` pour remplacer entièrement la feuille de
style du thème.

Utilisez cette couche avec parcimonie — vous perdez les mises à jour du thème pour
tout fichier que vous remplacez. Les couches 1 et 2 couvrent presque tout besoin de
personnalisation ; ne recourez à la couche 3 que lorsque vous avez besoin de forker.

## Clés d'habillage à l'échelle du site

Clés de premier niveau de `site.toml`, distinctes des tables `[juicerXxx]` par
thème. Chaque thème les lit, sauf là où le tableau dit autre chose.

| Clé                     | Type      | Défaut  | Quoi |
|-------------------------|-----------|---------|------|
| `favicon`               | `String`  | non défini | Chemin utilisé dans `<link rel="icon">`. Le navigateur déduit le MIME de l'extension. |
| `hideJuicerCredit`      | `Boolean` | `false` | Mettez `true` pour omettre la ligne de pied de page « Built with juicer ». juicerblog n'a pas cette ligne. |
| `repoURL`               | `String`  | non défini | URL de l'hôte git. juicerdocs fait apparaître une icône GitHub dans la barre supérieure et un bouton « Star on GitHub » en page d'accueil quand défini ; juicerlanding montre l'icône de la barre, et juicerstudy un bouton en page d'accueil si `repoCTA` dans `[juicerstudy]` vaut `true` ; les autres thèmes l'ignorent. |
| `customCSS`             | `[String]`| non défini | Liste de chemins de feuilles de style à charger après le CSS du thème fourni — voir la couche 2 ci-dessus. |
| `authorsPath`           | `String`  | `/authors/` | Préfixe d'URL pour le listing d'équipe + les archives par auteur, que juicerblog, juicercafe et juicerchurch possèdent. Voir [Données de gabarit → authorsPath](/fr/reference/template-data/#renommer-le-préfixe-durl--authorspath). |
