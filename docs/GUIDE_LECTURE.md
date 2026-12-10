# Guide de lecture — comment le Revenant est construit

Ce guide est fait pour **apprendre en lisant** : il te dit dans quel ordre ouvrir les fichiers, et quelles **techniques** chaque fichier montre. À la fin, une marche à suivre pour faire **ta propre origin**.

Prérequis : Minecraft 1.21.1 (NeoForge), **Origins 1.55+** et **Apoli 1.147+** (les versions NeoForge d'Overgrown). La documentation des types Apoli est le [Handbook d'Overgrown](https://0vergrown.github.io/Handbook/).

---

## 0. Les trois couches d'une origin

| Couche | Où | Rôle |
|---|---|---|
| **L'origine** | `data/rvn/origins/revenant.json` | La fiche : nom, description, icône, impact, et la **liste des pouvoirs**. |
| **Les pouvoirs** (Apoli) | `data/rvn/powers/*.json` | Ce que le joueur **est** et **fait** : attributs, touches, conditions, actions. |
| **Les fonctions** (vanilla) | `data/rvn/function/**/*.mcfunction` | La logique qu'Apoli ne sait pas faire seul : compter, mémoriser, téléporter, construire. |

Règle d'or : **tout ce qu'Apoli sait faire en JSON se fait en JSON.** Les fonctions ne servent qu'à ce qui demande de la mémoire ou du calcul. Exemple pur Apoli : `powers/grasp.json` (Étreinte) n'appelle aucune fonction.

---

## 1. Par où commencer (ordre de lecture conseillé)

1. `data/origins/origin_layers/origin.json` — 5 lignes : comment **ajouter** une origine sans écraser celles des autres packs (`"replace": false`).
2. `data/rvn/origins/revenant.json` — la fiche. Note `"max_players": 1` : **un seul Revenant par monde**.
3. `powers/undying.json` — un `apoli:multiple` simple : trois sous-pouvoirs (pas de régénération, pas de nourriture, pas de faim).
4. `powers/vessel.json` — **le cœur** : des sous-pouvoirs qui s'activent selon un **score** (`rvn.vessel` = nombre de pièces en métal).
5. `function/vessel/count.mcfunction` — comment ce score est calculé (`execute if items`).
6. `powers/smash.json` + `function/smash/resolve.mcfunction` — un pouvoir actif qui **mélange** Apoli (le rayon) et une fonction (le calcul des dégâts).
7. `powers/souls.json` — les mises à mort, et l'action **bi-entité** (acteur / cible).
8. `function/veil/*` — la **Traversée** : mémoriser une position, téléporter entre dimensions avec des **macros**.
9. `dimension/`, `dimension_type/`, `worldgen/biome/` — une **dimension** entière en trois fichiers.
10. `skill_trees/*.json` — l'arbre des trois Voies : des nœuds qui **donnent des pouvoirs**.
11. `powers/legion_spawner.json` + `function/legion/*` — la Légion : le motif le plus avancé (voir 2.6).

---

## 2. Les techniques à retenir

### 2.1 Un score comme « état » partagé
Les fonctions écrivent un score, les pouvoirs le lisent avec la condition `apoli:scoreboard` :

```json
"condition": { "type": "apoli:scoreboard", "objective": "rvn.vessel", "comparison": "==", "compare_to": 0 }
```
Voir `powers/vessel.json` (état d'Ombre) et `powers/judgment.json`.

### 2.2 Une condition Apoli comme « tag » pour les fonctions
Une fonction ne sait pas lire une condition Apoli (`exposed_to_sun`, `possessing`...). Le pont : un sous-pouvoir pose un **tag** chaque tick quand la condition est vraie, la fonction le lit puis l'efface.
Voir `powers/core.json` (entrées `sun` et `possess_flag`) et la fin de `function/tick/player.mcfunction`.

### 2.3 Un score affiché comme jauge Apoli
Les scores restent la vérité ; les **ressources** Apoli servent à l'affichage :
```mcfunction
apoli:resource operation @s rvn:souls_bar = @s rvn.souls
```
Voir `function/hud/sync.mcfunction`. Note l'identifiant `rvn:souls_bar` : dans un `apoli:multiple`, le sous-pouvoir `bar` du pouvoir `rvn:souls` s'appelle **`rvn:souls_bar`**.

### 2.4 Faire tourner une fonction « pour les joueurs de l'origine »
Pas besoin de tag ni de `@a[...]` : un `apoli:action_over_time` d'intervalle 1 lance la fonction **seulement** pour ceux qui ont le pouvoir. Voir `powers/core.json` (entrée `tick`).

### 2.5 Mémoriser une position et y revenir (macros)
```mcfunction
$data modify storage rvn:ret p$(id).dim set from entity @s Dimension
$data modify storage rvn:ret p$(id).x set from entity @s Pos[0]
...
$execute in $(dim) run tp @s $(x) $(y) $(z)
```
Une **macro** (ligne qui commence par `$`) reçoit ses valeurs `$(...)` d'un objet NBT : `function rvn:veil/tp with storage rvn:ret p3`. Voir `function/veil/`.

### 2.6 Lancer une action Apoli « depuis » une fonction (la file d'attente)
Une fonction **ne peut pas** appeler une action Apoli (ex. `apoli:summon_clone`). L'astuce : la fonction remplit des scores « file d'attente » (`rvn.q1`...), et un pouvoir `apoli:action_over_time` conditionné sur ces scores fait l'action puis vide la file.
Voir `function/legion/plan.mcfunction` → `powers/legion_spawner.json`.

### 2.7 Des pouvoirs donnés par l'arbre de compétences
Les nœuds de `skill_trees/` ont un champ `"powers"`. Quand le joueur achète le nœud, Apoli lui donne ces pouvoirs. Certains sont de vrais pouvoirs actifs (`rvn:judgment`), d'autres de simples **drapeaux** : un `apoli:action_on_callback` qui pose un tag (`rvn.p_forge`) que les fonctions lisent. Voir `powers/path/*.json`.
`"excludes"` rend les trois **clés de voûte** exclusives entre elles.

### 2.8 Une même touche, deux pouvoirs
`rvn:arise` (Lever) et `rvn:grasp` (Étreinte) sont sur la même touche. Leurs conditions sont **opposées** : un écho à 6 blocs ou non. Voir `ECHO_NEAR` dans le générateur.

### 2.9 Les textes en deux langues
Chaque texte est `{"translate": "rvn.xxx", "fallback": "English text"}`. Le *fallback* s'affiche si le resource pack manque ; les traductions sont dans `assets/rvn/lang/en_us.json` et `fr_fr.json`.

### 2.10 L'écran d'origine : skin, bannière, badges
- **Skin** : champ `custom_gui` de l'origine → `{"background": "rvn:textures/gui/origin"}`. Le dossier doit contenir les mêmes images que le thème par défaut d'Origins, **aux mêmes tailles** (`background`, `border`, `name_plate`, `scroll_bar`, `impact/*`). `tools/gen/rvn_gui.py` part des images d'Origins et ne change que la matière.
- **Bannière** : une image coupée en tranches de **12 px** (la hauteur d'une ligne), chacune devient un caractère d'une police bitmap (`assets/rvn/font/slice.json`). La description affiche ces caractères les uns sous les autres.
- **Description = lore, badges = règles** : la description d'un pouvoir raconte, sans chiffres. Touches, coûts et valeurs sont dans les badges (`origins:tooltip`, icônes maison 16×16). Les textes sont dans `tools/gen/rvn_lore.py`.

### 2.12 Les avancements comme récit
Chaque avancement n'a qu'un critère `minecraft:impossible` : le jeu ne le donne jamais seul, ce sont les fonctions qui font `advancement grant` au bon moment (`tools/gen/rvn_extra.py`, fonction `hook()`).

### 2.13 Tester vite : le menu de debug
`/function rvn:debug` (opérateur) : boutons cliquables pour passer en Ombre, donner une armure, des âmes, monter l'Emprise, remplir l'Ossuaire, faire apparaître un écho, aller au royaume, remettre tout à zéro.

### 2.14 Un HUD sans mod : apoli:overlay
Le pouvoir `apoli:overlay` dessine des images du resource pack à l'écran. Ses champs (`x`, `width`, `u`...) acceptent des **expressions** qui lisent des ressources : `"width": "94 * min(1, resource(rvn:anchor) / 100)"` fait une barre qui se remplit, `"u": "16 * resource(rvn:hud_emp)"` choisit une case dans une bande d'images (les chiffres romains). Piège : `region_width` et `region_height` sont des **entiers fixes**, pas des expressions. Pour une barre qui se vide, on dessine donc la barre pleine, puis une bande « vide » uniforme posée sur la part manquante (une bande uniforme peut s'étirer sans se déformer).

Netteté : si `width` diffère de `region_width`, Minecraft réduit l'image. Les textures du HUD sont donc peintes 4 fois plus fines que l'interface, ce qui les garde lisses même avec une grande échelle d'interface.

Voir `tools/gen/rvn_hud.py` et `rvn_hudart.py`.

### 2.11 Un « choix de classe » avec l'arbre natif
Les quatre serments sont quatre nœuds frères avec `excludes` mutuels : en prendre un ferme les autres. Chaque nœud donne sa signature (`powers`) et un pouvoir « drapeau » qui pose des tags (`rvn.c_iron`…) lus par les fonctions. Renier = l'action `apoli:reset_skills` avec `refund: true`, déclenchée depuis une fonction par un score file d'attente (`rvn.respec`).

---

## 3. Le générateur

Tout le pack est écrit par `tools/gen/rvn_build.py` (+ `rvn_v2.py`, `rvn_oath.py`, `rvn_lore.py`, `rvn_art.py`, `rvn_gui.py`). Pourquoi ?
- les **deux langues** restent synchronisées (une seule fonction `T(clé, anglais, français)`) ;
- les blocs répétés (badges, conditions, nœuds de l'arbre) ne sont écrits qu'une fois ;
- `tools/gen/rvn_check.py` vérifie le pack **sans lancer le jeu** : fonctions appelées qui existent, macros bien formées, scores créés, pouvoirs tous donnés.

```powershell
python -X utf8 tools/gen/rvn_build.py datapack resourcepack
python -X utf8 tools/gen/rvn_art.py datapack resourcepack assets
python -X utf8 tools/gen/rvn_gui.py resourcepack
python -X utf8 tools/gen/rvn_check.py datapack
```

Tu peux aussi **ignorer le générateur** et lire directement les fichiers produits dans `datapack/` : ils sont indentés et commentés (en-têtes `#` des fonctions).

---

## 4. Fais ta propre origin (marche à suivre)

1. **Le fantasme en trois phrases** (voir `DESIGN.md` §2). Si tu ne peux pas le dire en trois phrases, ce n'est pas encore une origin.
2. **Une faiblesse qui découle du fantasme** (ici : sans armure, tu n'es rien).
3. **Une boucle** : qu'est-ce que le joueur fait toutes les 10 s, toutes les 10 min, toutes les 10 h ?
4. **Copie le squelette** : `origin_layers/origin.json`, une origine, un pouvoir `core` avec `tick` et `life`, `load.mcfunction`.
5. **Un pouvoir à la fois**, testé en jeu avant le suivant. Commence par les passifs, puis un actif pur Apoli (comme `grasp.json`).
6. **Les textes en `translate` + `fallback`** dès le début : ajouter une langue après coup est pénible.
7. **Vérifie sans lancer le jeu** (un petit script comme `rvn_check.py`), puis **en jeu** avec `/reload` et `/power list @s`.


## Ajouts 0.1.0-alpha.5

- `tools/gen/rvn_shroud.py` : le cinquième serment, le **Linceul** (assassin). Le Fondu (score `rvn.meld`, tag `rvn.melded`) et ses pouvoirs `shroud/*`. Les nœuds de l'arbre sont dans `rvn_v2.py`.
- `tools/gen/rvn_ascend.py` : l'**Ascension**, une croissance sans fin. Le coût est 400 + 100 × rang ; le palier vaut ⌊√rang⌋ ; les bonus passent par des macros (`ascend/hp`, `ascend/shadow`).
- `tools/gen/rvn_minionart.py` : les **modèles 3D des ombres**. Ce sont des fichiers `.geo.json` (format Bedrock / Blockbench) dans `assets/rvn/geo/`, affichés par le pouvoir `apoli:custom_model_render` que reçoit chaque clone. Les os `head`, `body`, `right_arm`… suivent les membres du joueur.
- `tools/gen/rvn_hudart.py` : le HUD en pixel art, à 1 pixel de texture pour 1 pixel d'interface.
