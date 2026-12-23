---
title: Thèmes
summary: Les douze thèmes fournis dans la boîte — à quoi sert chacun et lequel choisir.
weight: 40
---

Juicer fournit douze thèmes dans le répertoire `themes/` du dépôt. Ils sont tous
en CSS fait main, sans framework, avec une palette claire et une sombre, et ajustés
pour une forme de site spécifique. (juicerblog, juicercafe et juicerchurch n'ont pas
de bascule entre les deux : ils sont clairs
[tant que le site n'y change rien](/fr/reference/theming/).) Ils sont installés avec juicer, dans
`share/juicer/themes` ; pour en utiliser un sur votre propre site,
[copiez-le](/fr/getting-started/installation/#ajouter-un-thème) ou prenez-le avec
`juicer theme add` (la section de chaque thème montre les commandes). Dans les deux
cas, il faut aussi `juicercommon`, que tous partagent.

Le modèle de thématisation partagé — jetons de palette, `customCSS`, le motif de
surcharge par remplacement de fichier — réside dans
[Référence → Thématisation](/fr/reference/theming/) et s'applique à chaque thème
fourni ; cette page dit quels jetons chacun utilise.

## Lequel me faut-il ?

| Si votre site est surtout…                               | Utilisez…                                         |
|----------------------------------------------------------|---------------------------------------------------|
| Une documentation technique — navigation latérale, rail « sur cette page », recherche | [juicerdocs](/fr/themes/juicerdocs/)              |
| Un blogue — articles datés, signatures d'auteur, archives par mot-clé/année | [juicerblog](/themes/juicerblog/)                 |
| De la prose longue / des notes d'étude — essais, notes de bas de page, math | [juicerstudy](/themes/juicerstudy/)               |
| Une page d'atterrissage produit / SaaS                   | [juicerlanding](/themes/juicerlanding/)           |
| Un portfolio ou un site d'études de cas axé image        | [juicerportfolio](/themes/juicerportfolio/)       |
| Une galerie photo — l'œuvre *est* les photos             | [juicergallery](/themes/juicergallery/)           |
| Un wiki / Zettelkasten piloté par les rétroliens         | [juicerwiki](/themes/juicerwiki/)                 |
| Un site de recettes — ingrédients, méthodes, schema.org Recipe | [juicercook](/themes/juicercook/)                 |
| Un balado — lecteur audio, pièces jointes RSS, bande d'abonnement | [juicerpodcast](/themes/juicerpodcast/)           |
| Un site de café, restaurant ou petite entreprise         | [juicercafe](/themes/juicercafe/)                 |
| Un site d'église / ministère / communauté de foi         | [juicerchurch](/themes/juicerchurch/)             |
| Une référence d'API générée depuis les commentaires de documentation du code | [juicerapi](/themes/juicerapi/)                   |

## Ce que couvre chaque section

Chaque section de thème de ce groupe documente les trois mêmes couches :

- **Aperçu** — ce que le thème livre, quand le choisir, quand choisir autre chose.
- **Configuration** — chaque clé `site.toml` que le thème lit, chaque jeton de
  palette `[<theme>]`, chaque bouton de frontmatter par page.
- **Site de démonstration** — une démo en direct rendue avec le thème lui-même. Le
  pipeline de déploiement construit chaque démo (les sources résident sous
  `docs/demos/<theme>/`) dans `/themes/<theme>/demo/`, de sorte que la feuille sert
  la démo rendue à cette URL. L'exception est juicerdocs — ce site de documentation
  est construit avec juicerdocs, donc la feuille Site de démonstration de juicerdocs
  pointe en retour vers `/`.

[= note =]
Les sections des onze autres thèmes (juicerblog, juicerstudy, juicerlanding, …) ne
sont disponibles qu'en anglais ; les liens ci-dessus pointent vers
leurs pages anglaises. Seul juicerdocs — le thème qui propulse ce site — est traduit
en français.
[= /note =]
