---
title: Dépannage
summary: Les problèmes courants d'une installation neuve de juicer — et le correctif en une ligne pour chacun.
weight: 30
---

Cette page est organisée par **symptôme**, pas par fonctionnalité. Si quelque chose ne fonctionne pas, parcourez les titres à la recherche de ce que vous voyez à l'écran, puis lisez la cause et le correctif ci-dessous.

## Construction / installation

### `<src>: there is no site directory here` {#not-a-readable-directory-src}

**Cause.** Le chemin `-s <src>` n'existe pas ou n'est pas un répertoire. Souvent une faute de frappe ou une exécution depuis le mauvais répertoire courant.

**Correctif.** Utilisez un chemin absolu ou `pwd && ls <src>` pour confirmer que le répertoire existe depuis l'endroit où vous lancez juicer. La plupart des commandes juicer s'exécutent relativement au répertoire courant, donc `juicer build -s docs/demos/juicerblog` ne fonctionne que depuis la racine du dépôt.

### `unknown base configuration '<name>'` {#unknown-base-configuration-name}

**Cause.** Le drapeau `--config` référence une configuration de base qui n'existe pas. Les valeurs valides sont `simple`, `standard` (par défaut) et `norme`.

**Correctif.** Retirez le drapeau — `standard` convient à 99 % des sites. Si vous avez besoin d'une autre forme, voir [Configuration](/fr/reference/config/).

## Gabarits

### Une page demande un gabarit qui n'existe pas

**Cause.** Soit le thème ne fournit pas de gabarit portant ce nom, soit le frontmatter `layout:` d'une page en référence un qui n'existe pas. Le plus souvent c'est une faute de frappe (`layout: hime` au lieu de `layout: home`).

**Correctif.** Vérifiez le répertoire `layouts/_default/` du thème pour le fichier que vous nommez. Les thèmes peuvent se passer de certains gabarits (juicerblog fournit `home.html` et `archive.html` ; juicerdocs non). Un `layout:` qui nomme un gabarit manquant est une erreur, qui dit quelle page le demande.

### Une page s'affiche avec le mauvais gabarit

**Cause.** Le frontmatter `layout: foo` est pris en compte alors que vous ne vouliez pas le définir, ou l'inverse.

**Correctif.** Inspectez le frontmatter de la page — `layout:` est la dérogation ; retirez-le pour retomber sur le défaut du thème. Voir [Gabarits](/fr/concepts/templates/) pour les règles de sélection de gabarit.

### Un `_index.md` s'affiche comme un seul article au lieu d'une section

**Cause.** Le fichier n'est pas nommé `_index.md` (notez le tiret bas) ou se trouve dans le mauvais répertoire. Les pages de section DOIVENT être nommées exactement `_index.md` et résider à la racine de leur répertoire de section.

**Correctif.** Renommez `index.md` → `_index.md` et confirmez qu'il est à la racine de la section, pas imbriqué dans un sous-répertoire.

## Thèmes

### Le thème s'affiche sans aucun style

**Cause.** Le fichier CSS du thème n'est pas copié vers la sortie, OU le `<link rel=stylesheet>` référence un chemin qui ne se résout pas.

**Correctif.** Vérifiez d'abord que le `static/<theme>.css` du thème a été copié — `ls <dst>/<theme>.css`. S'il n'y est pas, vos clés `themeDir` / `theme` dans `site.toml` ne pointent pas vers le bon répertoire. Lancez avec `-v` et cherchez la ligne `themes: …` ; elle nomme les thèmes que juicer utilise réellement.

### `theme add <git-url>` échoue avec « no theme name could be taken from » {#theme-add-git-url-échoue-avec--could-not-derive-theme-name-}

**Cause.** L'URL git ne se termine pas par quelque chose d'utile (`.git`, `repo-name`). Fréquent avec des hôtes git personnalisés ou des formes d'URL inhabituelles.

**Correctif.** Passez `-n <name>` explicitement : `juicer theme add https://example.com/weird-url -n my-theme`.

### Un nouveau thème n'apparaît pas après `theme add`

**Cause.** Vous avez oublié de mettre à jour `site.toml` — `theme add` ne fait que cloner le répertoire ; il ne change pas le thème actif.

**Correctif.** Ajoutez `theme = "<name>"` à `site.toml`. Vérifiez avec `juicer config -s <src>` — il affiche les réglages par ordre alphabétique, dont le `theme` actif.

### Les ressources du site (logo, favicon) supplantent celles du thème, mais elles n'apparaissent pas

**Cause.** Les fichiers du site l'emportent BIEN sur ceux du thème, mais seulement quand le fichier réside au MÊME chemin relatif. Un `<src>/static/logo.png` du site supplante un `themes/X/static/logo.png` du thème — mais `<src>/img/logo.png` non, parce que le thème attend `static/`.

**Correctif.** Reproduisez exactement la structure de répertoires du thème. Voir [Thèmes](/fr/concepts/themes/) pour les règles de superposition.

## Fonctionnalités de blogue

### Les blocs de code ne sont pas colorés

**Cause.** juicer n'a pas de grammaire pour le langage de votre bloc. Il colore les langages courants sans aide ; Java, HCL et Terraform n'en font pas partie.

**Correctif.** Placez une grammaire TextMate dans `<src>/grammars/<langage>.tmLanguage.json`. Voir [juicerblog → Configuration](/themes/juicerblog/configuration/#syntax-highlighting).

### Le code coloré n'a pas de couleurs

**Cause.** La grammaire s'est chargée, mais votre thème n'a pas de CSS pour les classes `.hl-*` que le coloriseur émet.

**Correctif.** Les thèmes qui fournissent une palette (juicerblog, juicerdocs, juicerapi, juicerstudy) gèrent cela automatiquement. Pour un thème fait main, copiez le bloc `.hl-keyword` / `.hl-string` / `.hl-comment` / etc. depuis `themes/juicerblog/static/juicerblog.css` et adaptez les couleurs.

### Les archives par date `/2024/` etc. ne sont pas émises

**Cause.** Soit `dateArchives = true` n'est pas défini dans `site.toml`, SOIT le thème ne fournit pas `_default/date-year.html` et `date-month.html` (les archives d'un gabarit manquant sont ignorées silencieusement), SOIT aucun article n'a de `date:` explicite analysable dans son frontmatter.

**Correctif.** Confirmez les trois :

1. `grep dateArchives <src>/site.toml` renvoie `dateArchives = true`.
2. Le thème a les gabarits : `ls <theme>/layouts/_default/date-*.html`.
3. Au moins un article a `date: 2024-MM-DD` (ou similaire) dans son frontmatter — une page qui n'en a pas n'est dans aucune archive.

### Les pages de mots-clés n'incluent pas un article qui porte le mot-clé

**Cause.** Soit l'article a le frontmatter `static: true` (filtré de toutes les listes d'articles), soit le slug du mot-clé ne correspond pas à ce que vous avez tapé dans l'URL. Les mots-clés sont slugifiés (mis en minuscules, repliés en ASCII, les suites de caractères non alphanumériques réduites à `-`).

**Correctif.** Visitez `/tags/` pour voir le slug canonique que juicer a dérivé. Si votre article a `static: true`, c'est la raison — voir [juicerblog → Configuration](/themes/juicerblog/configuration/#per-page-frontmatter).

### La page d'archive d'un auteur est vide même si l'auteur a des articles

**Cause.** La valeur du frontmatter `author:` (ou `authors:`) ne correspond à aucun `id` du registre `[[authors]]`. juicer en avertit et retombe sur une ébauche `{id: <typo>}` pour que les gabarits puissent encore le nommer, mais l'article n'est dans l'archive d'aucun auteur. Un auteur sans aucun article n'a pas de page d'archive.

**Correctif.** Cherchez dans la sortie de la construction `no author in the configuration's 'authors' has the id '<typo>'` : le message nomme le fichier et la ligne. Corrigez la page, ou l'`id =` du bloc `[[authors]]` de votre `site.toml`.

### Les permaliens `[permalinks]` ne s'appliquent pas

**Cause.** Le nom de section dans `[permalinks]` ne correspond pas au répertoire de contenu. `[permalinks] posts = ":year/:slug/"` ne s'applique qu'aux pages sous `content/posts/` — les articles à la racine de `content/` ne sont pas affectés.

**Correctif.** Soit déplacez les articles sous `content/posts/` (recommandé pour les blogues), soit listez les noms de section que vous avez réellement dans `[permalinks]`.

### Les alias redirigent au mauvais endroit

**Cause.** La liste `aliases:` est sur la mauvaise page. Un alias est une **ancienne** adresse, et il mène à la page dont le frontmatter le liste.

**Correctif.** Mettez les anciennes adresses dans le frontmatter de la page où elles doivent mener, chacune comptée depuis le haut du site : `aliases: [/old-name/, /blog/even-older/]`. Vérifiez le HTML d'alias rendu à `<dst>/<alias>/index.html` pour voir quelle URL de redirection a été inscrite.

## Serveur / rechargement à chaud

### `juicer serve` dit que le port est occupé

**Cause.** Un autre processus (souvent un `juicer serve` précédent que vous avez oublié d'arrêter) occupe le port.

**Correctif.** Passez un autre port : `-p 8089`.

### Le rechargement à chaud ne se déclenche pas quand j'enregistre un fichier markdown

**Cause.** La page n'a pas été ouverte depuis le serveur de développement, OU le fichier enregistré est hors de ce que le site lit.

**Correctif.** Ouvrez la page via `http://localhost:<port>/`, et non par une URL `file://`. Dans les outils de développement du navigateur → Réseau, vous devriez voir une requête de longue durée vers `/__juicer/wait`. Si une construction a échoué, la page ouverte montre l'erreur.

### Le navigateur affiche l'ancien contenu même après un enregistrement

**Cause.** Un service worker ou un proxy conserve la page. `serve` demande lui-même au navigateur de ne rien mettre en cache.

**Correctif.** Rechargement forcé (Cmd-Maj-R / Ctrl-Maj-R). Si cela ne corrige pas, outils de développement → Application → Service Workers → désinscrire.

## Gabarits (templates)

### « there is no variable X » au moment de la construction {#unknown-variable-x-au-moment-de-la-construction}

**Cause.** Une référence `{{ X }}` pointe vers une variable qui n'est pas dans la portée à ce point du rendu — souvent un champ écrit sans son point initial. Un champ absent, tel `{{ .page.subtitle }}` sur une page qui n'en a pas, n'est pas une erreur : il donne un texte vide.

**Correctif.** La plupart des variables proviennent de trois sources : `.page.<...>` (frontmatter par page + champs calculés), `.site.<...>` (configuration du site + index globaux), ou des affectations locales `:=`. Consultez [Données de gabarit](/fr/reference/template-data/) pour les formes disponibles. Un piège courant dans les boucles `for` : `.foo` se résout par rapport à l'élément itéré courant, pas à la portée externe — utilisez `$.foo` pour remonter à la racine des données.

### Le contenu du corps markdown ne rend pas ses boucles `{{ for ... }}`

**Cause.** **Intentionnel**, pas un bogue. Les gabarits squiggly à l'intérieur d'un corps markdown sont traités comme du texte littéral. Seuls les fichiers de `layouts/`, `partials/` et `shortcodes/` exécutent des gabarits.

**Correctif.** Déplacez la boucle dans le gabarit de la page, ou dans un [shortcode](/fr/concepts/shortcodes/) que le markdown appelle.

## Quand rien ne fonctionne

Lancez avec `-v` (verbeux) pour voir ce que juicer a lu du site — ses pages, ses thèmes et ses gabarits :

```bash
juicer build -s <src> -v
```

Les avertissements et les erreurs nomment le fichier et la ligne en cause. Collez la sortie dans une [issue GitHub](https://github.com/sysl-lang/juicer/issues) avec le plus petit cas reproductible qui la fait apparaître.
