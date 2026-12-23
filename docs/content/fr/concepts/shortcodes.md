---
title: Shortcodes
summary: Des gabarits intégrables au markdown pour les encadrés, onglets, intégrations et plus.
weight: 40
---

Les shortcodes permettent aux auteurs d'invoquer des gabarits HTML depuis l'intérieur du markdown sans écrire de HTML brut. Ils utilisent une syntaxe crochet-égal pour éviter les collisions avec le markdown et avec squiggly :

```markdown
\[= shortcode-name positional "another arg" key="value" =]
optional body content
\[= /shortcode-name =]
```

Le contenu du corps est capturé brut et exposé au gabarit via `.content` ; les arguments positionnels deviennent `.args` (une liste) ; les arguments nommés deviennent `.<name>`.

Un shortcode sans corps se ferme lui-même : `\[= kbd "Ctrl+K" /=]`. Une valeur est entre guillemets doubles ou simples, sur une seule ligne ; une barre oblique inverse devant un guillemet le garde dans la valeur. Les guillemets peuvent être omis quand la valeur n'a que des lettres, des chiffres, `_`, `-`, `:` et `/`, et ne commence pas par `/`. Donner deux fois le même argument nommé est une erreur.

## Ce que juicerdocs fournit

juicerdocs met en forme un ensemble utile que possède chaque thème fourni (les gabarits sont dans `juicercommon`). Quelques exemples :

[= note =]
**Les encadrés de note** comme celui-ci s'écrivent avec `\[= note =] ... \[= /note =]`. Nous avons les variantes `tip`, `warning` et `danger` pour différentes couleurs et icônes.
[= /note =]

[= tip =]
**Astuce :** si vous rédigez beaucoup de documentation structurée, les shortcodes `steps`, `tabs` et `filetree` vous épargnent beaucoup de HTML.
[= /tip =]

[= warning =]
**Attention :** les shortcodes sont lus *avant* l'analyse du markdown ; celui qui est écrit dans un bloc ou un fragment de code y est donc développé aussi. Pour montrer la syntaxe elle-même, mettez une barre oblique inverse devant le crochet : `\\[=` ou `\\[~`.
[= /warning =]

[= danger =]
**À ne pas faire :** n'exposez jamais directement dans le HTML un shortcode qui prend une entrée utilisateur. Passez-la par `htmlEscape` ; `markdownify` ne protège pas, car il laisse passer le HTML.
[= /danger =]

## Onglets

La paire `tabs` / `tab` donne du contenu à onglets. Utile pour montrer plusieurs façons de faire la même chose :

[= tabs =]
[= tab "Homebrew" =]
```bash
brew install sysl-lang/tap/juicer
```
[= /tab =]
[= tab "Depuis les sources" =]
```bash
git clone https://github.com/sysl-lang/juicer.git
cd juicer
sysl build .
```
[= /tab =]
[= /tabs =]

## Étapes

Utilisez `\[= steps =]` et écrivez des titres `## Nom de l'étape` à l'intérieur ; ils sont numérotés automatiquement :

[= steps =]
## Installer Juicer

Lancez `brew install sysl-lang/tap/juicer` et vérifiez avec `juicer --help`.

## Créer un répertoire de site

Créez `site.toml`, un dossier `content/` et `layouts/_default/`.

## Construire et servir

Lancez `juicer serve -s .` et ouvrez <http://localhost:8080>.
[= /steps =]

## Arborescences de fichiers

`\[= filetree =]` n'est qu'une boîte à chasse fixe — collez à l'intérieur un listing en arborescence :

[= filetree =]
my-site/
├── content/
│   ├── _index.md
│   └── about.md
├── layouts/
│   └── _default/
│       ├── file.html
│       └── folder.html
└── site.toml
[= /filetree =]

## Éléments en ligne

Appuyez sur [= kbd "Ctrl+K" /=] pour activer la recherche. Étiquetez vos pages alpha avec [= badge "alpha" /=] pour que les lecteurs le sachent.

## Sections repliables

Idéal pour les FAQ et les « montre-moi la version longue » :

[= collapse "Pourquoi pas de frontmatter JSON ?" =]
Le format du frontmatter est YAML parce que YAML couvre le cas d'usage avec aisance et que prendre en charge trois formats (YAML, TOML, JSON) triple la surface à maintenir correcte. Le JSON dans le markdown est aussi visuellement bruyant.
[= /collapse =]

[= collapse "Et le frontmatter TOML ?" =]
Même réponse. La configuration du site est en TOML ; les métadonnées par page sont en YAML ; cela fait deux formats, mais ils vivent dans des fichiers différents, et la distinction est facile à retenir.
[= /collapse =]

## Boutons

Pour les pages d'atterrissage et les appels à l'action :

[= buttons =]
[= button "Commencer" href="/fr/getting-started/" primary="true" /=]
[= button "Parcourir sur GitHub" href="https://github.com/sysl-lang/juicer" /=]
[= /buttons =]

## Cartes de dépôt GitHub

`\[= github "owner/repo" /=]` rend une carte cliquable :

[= github "sysl-lang/juicer" /=]

## Intégrations YouTube

`\[= youtube "<video-id>" /=]` intègre un iframe respectueux de la vie privée (`youtube-nocookie.com`).

## Écrire le vôtre

Déposez un gabarit dans `<theme>/shortcodes/<name>.html` (ou `<site>/shortcodes/<name>.html`). À l'intérieur, vous avez accès à :

| Variable  | Rôle |
|-----------|------|
| `.args`   | Arguments positionnels — une liste de chaînes |
| `.<name>` | Chaque argument nommé par sa clé |
| `.content`| Le corps, si le shortcode est délimité |

Utilisez la fonction native `markdownify` pour rendre le corps comme du markdown :

```squiggly
<div class="my-callout">
  {{ markdownify .content }}
</div>
```

Les liens et les images du corps fonctionnent comme dans le reste de la
page : `[suite](next.md)` mène à cette page, un lien par référence trouve
sa définition n'importe où dans la page, et un lien qui ne mène nulle part
donne un avertissement à la ligne de l'appel. Il en va de même pour un
argument que le gabarit passe à `markdownify` ou à `inlinify`. Un lien que
le gabarit écrit lui-même en HTML reste tel quel : utilisez-y `relURL`.
Dans un shortcode différé, les liens relatifs du markdown pris dans `.page`
ou `.site` partent du haut du site, comme dans un layout.

## Deux passes : immédiate vs différée

Juicer exécute les shortcodes en **deux passes** :

1. **Immédiate** — le délimiteur classique `\[= name =]`. S'exécute *avant*
   l'analyse du markdown, de sorte que la sortie du shortcode traverse
   l'analyseur markdown. Idéal pour les shortcodes dont le corps est du markdown
   (encadrés, onglets, sections repliables, …). Le compromis : cette passe a lieu
   avant que le pipeline page + section + site n'assemble ses données, donc
   le gabarit du shortcode ne voit que `.args`, les clés nommées et
   `.content` — pas de `.page` ni de `.site`.
2. **Différée** — le délimiteur `\[~ name ~]`. S'exécute *après* que le
   pipeline a terminé, sur le corps HTML déjà rendu. Le gabarit du
   shortcode peut atteindre `.page.title`, `.page.pages`,
   `.page.subsections` et l'intégralité de `.site.*`.
   Compromis : le shortcode émet du HTML directement (l'analyseur markdown
   a déjà tourné), passez donc le markdown par `markdownify` explicitement
   si vous en avez besoin.

```markdown
\[= note =]Immédiate — émet du markdown que l'analyseur rend ensuite.\[= /note =]

\[~ pagebadge /~]
```

```squiggly
{{ // shortcodes/pagebadge.html — accède à .page.title, doit donc être
   //  invoqué depuis la passe différée.                              }}
<span class="badge">{{ .page.title }}</span>
```

Les deux passes recherchent les gabarits dans le même répertoire `shortcodes/` ; le
délimiteur choisit quelle passe exécute le gabarit. Un gabarit qui ne
référence ni `.page` ni `.site` peut être invoqué depuis l'une ou l'autre.
