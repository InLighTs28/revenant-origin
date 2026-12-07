# Piste Figura — l'armure creuse

## L'idée

Le Revenant **est** son armure. Le modèle Figura le montre littéralement :

- là où tu portes une pièce de **métal**, l'armure s'affiche normalement ;
- là où il n'y a **rien**, il n'y a **pas de corps** : un plastron sans heaume flotte sans tête, des bottes sans jambières marchent seules ;
- sans **aucune** pièce, l'âme réapparaît entière (le datapack la rend translucide avec `apoli:model_color`) ;
- des **yeux de feu d'âme** brillent dans le heaume, et une brume d'âmes s'échappe tant que l'armure est incomplète.

C'est la version visuelle de la règle de jeu « ton armure est ton corps » : un joueur qui te croise **lit ton état** sans menu.

## Ce qui est fait (v0.1, non testé en jeu)

`figura/revenant/` : `avatar.json` + `script.lua`, **sans modèle 3D**. Le script ne fait que montrer/cacher les morceaux du joueur vanilla (`vanilla_model.HEAD`, `BODY`...) selon l'équipement, et lancer des particules. Il est installé dans `<instance>/figura/avatars/revenant/` : dans Figura, ouvre le menu (touche du menu Figura), sélectionne **Revenant**, puis **Upload** si tu veux que les autres le voient.

Pourquoi sans modèle : rester léger (bien en dessous de la limite de taille d'un avatar), lisible pour quelqu'un qui découvre Figura, et compatible avec n'importe quelle peau.

## Pistes pour la suite

| Étape | Effet | Outil |
|---|---|---|
| 1 | Yeux **émissifs** (qui brillent dans le noir) au lieu de particules | un petit `.bbmodel` (deux cubes) avec texture émissive |
| 2 | Une **cape de brume** animée qui flotte derrière l'armure | `.bbmodel` + animation |
| 3 | La **masse** du Revenant en main | modèle d'objet dans l'avatar |
| 4 | Lire l'état du datapack (Ancrage, Légion) | Figura ne lit pas les scores ; on peut passer par l'équipement (`custom_data`) ou par un effet visible |

Règle : rester sous ~100 Kio (limite de l'avatar en ligne).
