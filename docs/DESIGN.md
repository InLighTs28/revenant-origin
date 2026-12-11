# Revenant · L'Enchâssé — document de design (v2)

> *« Il n'y avait pas de salle de festin. Seulement le gris. Alors j'ai bâti la mienne, âme par âme. »*

Ce document explique **ce qu'est l'origin**, **pourquoi chaque pouvoir existe** et **comment tout s'emboîte**.
Il s'adresse au joueur curieux et au créateur qui veut apprendre à **concevoir** une origin avant de l'écrire en JSON.
La partie technique (quel fichier fait quoi) est dans [`GUIDE_LECTURE.md`](GUIDE_LECTURE.md).

Les points marqués **⚑ À VALIDER** sont des choix structurants qui attendent l'avis de l'auteur.

---

## 1. L'idée

### 1.1 Deux sources, un même fantasme

| | Mordekaiser (Runeterra) | Sung Jin-Woo (Solo Leveling) | Ce que l'origin en garde |
|---|---|---|---|
| Départ | Un seigneur de guerre mort, qui ne trouve qu'un désert gris dans l'au-delà. | Le chasseur le plus faible du monde. | Tu commences **au plus bas** : une âme sans corps. |
| Le corps | Son esprit est lié à une **armure** ; sans elle, il ne peut pas revenir (LeBlanc la garde scellée). | — | **L'Enveloppe** : tes pièces d'armure en métal sont ton corps. |
| La croissance | Il bâtit son royaume des morts **avec les âmes** de ceux qu'il a tués ; les âmes y sont une monnaie. | Il monte de niveau en tuant, seul, et devient le plus fort. | Les **âmes** sont ta monnaie, ta nourriture et ta progression. |
| L'armée | Il lève ses soldats tombés comme des ombres liées. | **« Lève-toi »** : il extrait l'ombre des ennemis vaincus et en fait des soldats. | **Lever** : après une mise à mort, tu peux arracher l'ombre de la victime et l'enrôler dans ta **Légion**. |
| Le domaine | Le royaume des morts, où il entraîne ses ennemis en duel (son ultime). | Le domaine du Monarque des ombres. | Les **Confins Cendrés**, ta dimension, et le **Jugement**. |
| Le nom | Il renonce à son nom de vivant et prend un nom dans la langue des morts. | — | À ta renaissance, tu reçois un **nom d'esprit**. |

Autres revenants de Runeterra utilisés comme idées : Thresh (la lanterne qui garde les âmes : on peut **perdre** ce qu'on porte), Viego (la Brume noire qui **possède** les corps), Yorick (les âmes qui l'**escortent**), Kalista (le **pacte** et le serment), la Brume et les **Moissons noires** (des nuits où les morts reviennent).

**Aucun nom, texte, visuel ou son de Riot Games ou de Solo Leveling n'est repris.** On ne garde que des idées de jeu.

### 1.2 La règle de cohérence

Chaque pouvoir doit pouvoir se raconter **en une phrase de lore** et se jouer **en une phrase de gameplay**. Si l'une des deux manque, il n'a rien à faire là.

---

## 2. L'Unique

**Il n'y a qu'un Revenant par monde.** ⚑ À VALIDER

Origins 1.55 le permet nativement : le champ `"max_players": 1` dans le fichier de l'origine. Tant qu'un joueur est Revenant, les autres voient l'origine prise.

Ce choix change tout le design :

- Le Revenant n'est pas « une classe de plus » : c'est **un personnage du monde**, comme un boss qui serait un joueur. Les autres le croisent, s'allient à lui, ou se liguent contre lui.
- Il peut donc être **plus marquant** qu'une origin normale... à condition de ne pas **écraser** les autres. Toute la section 6 est là pour ça.

---

## 3. La boucle de jeu

### 3.1 La seconde : chasser

Enchaîner les coups allume la **Marée funèbre**. L'**Écrasement** punit une cible isolée. La **Carapace** se garde pour le bon moment.

### 3.2 La minute : le choix après chaque mise à mort

Quand une créature meurt sous tes coups, son **écho** flotte 6 secondes au-dessus du corps. Tu choisis :

| | **Dévorer** (par défaut) | **Lever** (touche Active 3) |
|---|---|---|
| Ce que ça fait | L'écho rejoint ta réserve : **+âmes** et un peu de **vie**. | Tu tentes d'arracher l'ombre de la créature pour l'enrôler dans ta **Légion**. |
| Coût | Rien. | Des âmes portées. La chance dépend de la force de la créature et de ton Emprise. 3 essais, comme dans Solo Leveling. |
| Pourquoi choisir | Survivre, monter. | Grandir en largeur : soldats, collection, légendaires. |

C'est la **décision centrale** de l'origin : **me soigner maintenant, ou investir dans ma Légion ?**

### 3.3 La séance : partir, revenir

```
   chasser ─► âmes portées (à risque) ─► Traversée ─► Autel : déposer (en sécurité)
      ▲                                                     │
      │                                                     ▼
      └── Légion plus forte, nouvelles Voies ◄── Emprise, façonnage, Ossuaire
```

**À ta mort, tu perds la moitié des âmes portées.** Rester dehors pour gagner plus, ou rentrer pour ne rien perdre : c'est la tension de la séance (la lanterne de Thresh).

### 3.4 Le long terme : devenir le Monarque des cendres

- **Emprise** : 5 paliers, payés avec les âmes déposées.
- **Les trois Voies** (section 4) : un arbre de compétences où l'on ne peut pas tout prendre.
- **Le Codex des âmes** : chaque espèce tuée pour la première fois s'inscrit au Codex et rapporte un bonus. Pousse à **explorer** au lieu de farmer.
- **Les Ombres légendaires** : Wither, Warden, Gardien ancien, Dragon. Chacun peut être **levé** une seule fois par monde, et devient un soldat unique.
- **Ton royaume** : un désert gris qui se remplit de tes victoires.

---

## 4. La non-linéarité : les quatre Serments

Jusqu'au **palier d'Emprise 2**, tous les Revenants partagent le même noyau : l'Enveloppe, les âmes, l'Écrasement, la Marée, Lever et la Légion, la Traversée. Au palier 2, l'Autel annonce que **le Seuil s'ouvre** : dans l'arbre (touche K), on prête **un serment parmi quatre**. C'est le « changement de classe » : plusieurs choix possibles, un seul pris, et il donne une identité à la partie.

| Serment | Rôle | Signature (active 2, debout) | Branche | Prix ou don |
|---|---|---|---|---|
| **Fer** · le Tyran | première ligne, duels | Carapace de soupirs | Étreinte, Fer trempé, Jugement, Forge, clé Indestructible | une seule ombre à la fois |
| **Ombres** · le Nécromant | une armée | Ralliement (ombres téléportées, Force + Vitesse 8 s) | Légion élargie, Appel, Crépuscule, Ossuaire, clé Roi des tombes | ombres-chevaliers, +1 ombre active |
| **Voile** · le Passeur | mobilité, royaume | Pas du voile (8 blocs, jamais à travers un mur) | Trône, Moisson nocturne, Ancrage profond, Marche-brume, clé Souverain | Traversée gratuite |
| **Veille** · le Gardien | soutien du groupe | Rempart d'âmes (Absorption II + Résistance à tous les joueurs à 8 blocs) | Pacte, Sursis, Lanterne, Ombres gardiennes, clé Phare | les kills des alliés le nourrissent (Pacte) |

Règles :
- Un serment coûte **4 points**, exactement les points des paliers 1 et 2 : le Seuil tombe au palier 2 sans règle en plus.
- Les quatre nœuds de serment s'**excluent** (`excludes`) : c'est l'arbre natif d'Apoli qui fait le choix de classe.
- Les quatre signatures sont sur **la même touche** : on n'en a jamais qu'une.
- On peut **renier** son serment à l'Autel (100 âmes déposées) : l'arbre est remis à zéro, les points rendus.
- Points : 2 par palier (10), +1 par ombre légendaire (4) ; serment 4 + branche 8 : la branche complète demande des légendaires.

Pourquoi c'est sain en multijoueur : le Revenant reste unique, mais deux serments sur quatre (Veille, et dans une moindre mesure Voile avec ses pas qui ne traversent pas les murs) sont pensés pour **jouer avec les autres** plutôt qu'au-dessus d'eux. Le Gardien grandit grâce aux kills de ses alliés au lieu de les leur voler.

Autres sources de non-linéarité :

- **Quelles ombres garder** : l'Ossuaire a peu de places. On choisit sa Légion.
- **L'ordre d'exploration** : le Codex récompense la nouveauté, pas un chemin imposé.
- **Le royaume** : les ouvrages se bâtissent dans l'ordre qu'on veut.

---

## 5. L'immersion dans Minecraft

Le Revenant s'appuie sur ce que Minecraft dit **déjà** des âmes, au lieu d'inventer un monde à côté.

| Élément vanilla | Ce qu'il devient |
|---|---|
| Armures (mailles → fer → diamant → netherite) | La progression de **ton corps**. Ta première armure en fer est un vrai moment. |
| Vallée des âmes (sable/terre des âmes, feu d'âme) | Le voile y est **mince** : Traversée gratuite, Lever plus facile. |
| Sculk et catalyseurs (ils dévorent l'XP des morts) | Une mise à mort près d'un catalyseur laisse un écho plus fort. Les Cités antiques sont des lieux de deuil. |
| Le Warden, le Wither, le Gardien ancien, le Dragon | Les **âmes majeures**, et les quatre **Ombres légendaires**. |
| Le jour et la nuit | **La Légion par la nuit, le fer par le jour** : les ombres se dissipent au soleil (sauf nœud de la Voie des Ombres). L'Ombre (sans armure) s'efface plus vite au soleil. |
| L'eau | **Le fer coule** : l'eau profonde est un piège pour un Revenant lourd. |
| Le lit | Dans tes Confins, tu peux **renaître dans ton royaume**. |

---

## 6. L'équilibre sur un serveur

L'objectif : un Revenant **puissant et unique**, sans creuser l'écart avec les autres joueurs. Six règles.

### R1 · La puissance va en largeur, pas en hauteur
Les statistiques personnelles sont **plafonnées** (au plus +8 PV, +2 robustesse). Le Revenant ne tape pas deux fois plus fort qu'un joueur en netherite : il a **plus d'options** (Légion, royaume, contrôle).

### R2 · La Légion est petite et a un prix
- 1 ombre active au départ, **4 au maximum**.
- Une ombre est **plus faible qu'un joueur équipé** (elle gagne en rang, mais avec un plafond).
- Entretien : chaque minute d'ombre active coûte des âmes portées.
- **Les ombres se dissipent au soleil** par défaut.

### R3 · Toujours une parade visible
- **Briser l'armure**, c'est briser le Revenant : sans pièce de métal, il redevient une Ombre (−75 % de dégâts).
- Il **coule** dans l'eau, il est **lent** en Forteresse, il **ne guérit pas** seul.
- Le Jugement s'annonce (son, particules) et a une longue recharge.

### R4 · Ce qui le rend fort profite aussi aux autres
- **Les Pactes** (Voie du Royaume) : un joueur qui **accepte** un pacte reçoit une faveur (une ombre d'escorte, ou garder son inventaire une fois) ; le Revenant reçoit une dîme d'âmes sur ses mises à mort. Le Revenant devient un **chef de faction**, pas un solitaire hors norme.
- **Les Moissons noires** (événement) : certaines nuits, plus il est puissant, plus la Brume monte et les morts se lèvent... **pour tout le monde**. Les autres joueurs y gagnent du butin. Le Revenant peut les aider ou les laisser se débrouiller.

### R5 · Pas de farm
Le **Codex** : une même espèce rapporte de moins en moins d'âmes si on en tue beaucoup en peu de temps. Une ferme à zombies devient vite inutile ; il faut **voyager**.

### R6 · La succession (contre-jeu ultime) ⚑ À VALIDER
Comme LeBlanc qui a scellé l'armure de Mordekaiser : un joueur qui **tue le Revenant** récupère un **Fragment de sceau**. Trois fragments réunis lors d'un rituel **scellent** le Revenant : il perd l'origine et la place se libère pour quelqu'un d'autre. Option à activer ou non par le serveur.

### Réglages serveur
Des réglages simples (scores) permettent à l'admin de couper : le Jugement sur les joueurs, la succession, les Moissons noires.

---

## 7. Les pouvoirs en détail

### 7.1 Passifs

**L'Enveloppe.** Ton corps = tes pièces d'armure **en métal** (mailles, fer, or, diamant, netherite). Le cuir et la carapace de tortue se portent mais ne retiennent pas une âme.

| Pièces | État | Effet |
|---|---|---|
| 0 | **Ombre** | Translucide, dégâts infligés **−75 %**, chute lente sans dégâts. L'**Ancrage** baisse (1 %/s, 3 %/s au soleil). À 0 % : **arraché au monde** vers les Confins (on n'y meurt pas, on y est jeté). Pouvoir propre : **Usurpation** (posséder une créature 30 s). |
| 1+ | Enchâssé | +2 PV max et +10 % de résistance au recul **par pièce**. L'Ancrage remonte. Marée funèbre. |
| 2+ | Revenant | Écrasement. |
| 4 | **Forteresse** | +2 robustesse, −8 % de vitesse. |

**Les âmes.** Créature : +1 (et +½ cœur). Joueur : +5. Boss : +25. Portées : 50 + 50 par palier d'Emprise. **La moitié est perdue à la mort.** Les âmes déposées à l'Autel ne se perdent jamais.

**Faim des morts.** Pas de régénération naturelle, pas de nourriture (mais jamais faim).

**Le fer coule.** Avec 3 pièces ou plus, tu coules dans l'eau.

**Marée funèbre.** Chaque coup : +1 charge (3 max, 4 s). À 3 charges : aura de cendres (1 dégât/s aux hostiles, rayon 4) et Vitesse I.

### 7.2 Actifs (touches Origins)

| Touche | Pouvoir | Voie | Effet |
|---|---|---|---|
| Active 1 | **Écrasement** | base | Frappe en ligne sur 5 blocs, 5 dégâts d'âme (+1/palier), ×1,5 sur une cible seule. 6 s. |
| Active 1 (en Ombre) | **Usurpation** | base | Possède la créature visée 30 s. 60 s. *Expérimental.* |
| Active 2 | **Carapace de soupirs** | Fer | Réserve remplie par tes coups → absorption 4 s ; rappui = soin. 12 s. |
| Active 3 | **Lever** | base | Sur un écho : tente d'enrôler l'ombre. |
| Accroupi + Active 1 | **Jugement des Cendres** | Fer | Emporte la cible 10 s dans ton royaume. Victoire : +10 âmes, Force + Résistance 90 s. 150 s. |
| Accroupi + Active 2 | **Traversée** | base | Passe le voile (5 âmes depuis le monde, gratuit dans une vallée des âmes). 30 s. |
| Accroupi + Active 3 | **Légion** | base | Appelle ou renvoie tes ombres. |
| Nœud | **Étreinte** | Fer | Griffe sur 8 blocs : dégâts et attire les cibles. |

### 7.3 Les Confins Cendrés

Un désert gris et plat, nuit éternelle, brume épaisse, cendres qui flottent, aucun monstre. **Le gris que Mordekaiser a trouvé en mourant.**

- Un **domaine par Revenant** (4096 blocs d'écart, au cas où l'unicité serait désactivée).
- À la première arrivée, l'**Autel** sort du sol. Clic droit : déposer, monter l'Emprise, façonner, gérer l'**Ossuaire** (la Légion).
- Dans les Confins : Régénération I, aucun effacement.
- Ouvrages : Piliers funéraires (20), Cercle du Jugement (40), Remparts (80), Trône (150, s'y tenir accroupi rend toute la vie), Forge de l'enveloppe (Emprise 4).

### 7.4 L'Emprise

| Palier | Coût (âmes déposées) | Gain |
|---|---|---|
| 1 · Seigneur de cendres | 30 | 1 point de Voie, 100 âmes portables |
| 2 · Geôlier | 100 | 1 point, 2 ombres actives |
| 3 · Juge | 250 | 1 point |
| 4 · Forgeron d'âmes | 600 | 1 point, 3 ombres actives |
| 5 · Dernier Règne | 1200 | 1 point, 4 ombres actives, âmes doublées en Forteresse |

---

## 8. Ce qui est technique et risqué (à vérifier en jeu)

| Mécanique | Outil Apoli | Risque |
|---|---|---|
| Légion | `apoli:summon_clone` (soldats qui attaquent, texture personnalisée, pouvoirs donnés au clone) | Le comportement exact des clones (cibles, persistance) n'est pas documenté en détail. Plan B : `apoli:summon_minion` (suivent, mais n'attaquent pas). |
| Usurpation | `apoli:possess` | Idem. |
| Unicité | `"max_players": 1` dans l'origine | Champ présent dans Origins 1.55, pas encore testé. |
| Retour des cibles du Jugement | fonctions macro + stockage | Déconnexion pendant le duel. |

---

## 9. Pistes pour plus tard

- **Modèle Figura** : avatar premium, distribué à part (contenu payant, hors de ce dépôt).
- **HUD propre** (jauge d'Ancrage en flamme, compteur d'âmes, icônes de la Légion), à la manière de ZyoN.
- **Une masse forgée d'âmes**, propre au Revenant.


## Ajouts 0.1.0-alpha.5

- `tools/gen/rvn_shroud.py` : le cinquième serment, le **Linceul** (assassin). Le Fondu (score `rvn.meld`, tag `rvn.melded`) et ses pouvoirs `shroud/*`. Les nœuds de l'arbre sont dans `rvn_v2.py`.
- `tools/gen/rvn_ascend.py` : l'**Ascension**, une croissance sans fin. Le coût est 400 + 100 × rang ; le palier vaut ⌊√rang⌋ ; les bonus passent par des macros (`ascend/hp`, `ascend/shadow`).
- `tools/gen/rvn_minionart.py` : les **modèles 3D des ombres**. Ce sont des fichiers `.geo.json` (format Bedrock / Blockbench) dans `assets/rvn/geo/`, affichés par le pouvoir `apoli:custom_model_render` que reçoit chaque clone. Les os `head`, `body`, `right_arm`… suivent les membres du joueur.
- `tools/gen/rvn_hudart.py` : le HUD en pixel art, à 1 pixel de texture pour 1 pixel d'interface.


## L'Appel (alpha.11)

Derrière le voile, le Revenant murmure. Il promet la puissance à qui dira son nom. Les vivants dressent un feu des âmes et l'appellent. Avec le vrai nom, un pacte les lie : il vient, et tient parole. Avec un faux nom, rien ne le retient : il vient libre, l'âme de l'invocateur lui est due, et il en trempe son Enveloppe.

Le récit s'inspire de l'idée d'un tyran ramené par des invocateurs qui se trompent sur son nom. Les noms, le rituel et les récompenses sont propres au Revenant. Le code est dans `tools/gen/rvn_calling.py`.

## Le Pacte (alpha.17)

L'appel par le vrai nom lie le Revenant à l'invocateur, qui devient son **contractant**.
- **Sceau** : l'invocateur fixe le prix, soit 10 niveaux pour un jour, soit 3 cœurs pour trois jours. Il reçoit le Contrat scellé.
- **Ordres** : Viens, Garde-moi, Moissonne, Ordonne (un ordre libre dit dans le chat), Libère-le.
- **Dîme** : chaque créature tuée par le contractant donne une âme au Revenant.
- **Parjure** : le Revenant peut toujours désobéir, mais il le paie. Il perd la moitié des âmes qu'il porte, subit Faiblesse et ne peut répondre à aucun appel pendant un jour. Le contractant récupère son prix.
- **Mort du contractant** : son âme revient au Revenant.
