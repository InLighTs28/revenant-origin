# rvn:origin/gained — le joueur vient de CHOISIR l'origine Revenant.
# Appelée par rvn:core (entity_action_gained). En tant que : le joueur.
function rvn:origin/added
scoreboard players set @s rvn.anchor 2000
scoreboard players set @s rvn.souls 0
scoreboard players set @s rvn.tide 0
scoreboard players set @s rvn.shell 0
scoreboard players set @s rvn.jt 0
scoreboard players set @s rvn.o1 0
scoreboard players set @s rvn.o2 0
scoreboard players set @s rvn.o3 0
scoreboard players set @s rvn.sppend 0
tag @s remove rvn.l4
tag @s remove rvn.l5
tag @s remove rvn.l6
tag @s remove rvn.l7
# La faim reste pleine pour toujours (pouvoir rvn:undying) : on la remplit une fois.
effect give @s minecraft:saturation 1 20 true
# Le nom d'esprit : un nom tiré au sort parmi 12.
execute store result score @s rvn.name run random value 0..11
# Départ « au plus bas » : aucune armure offerte. S'effacer ne tue pas, ça renvoie dans les Confins.
function rvn:origin/welcome
advancement revoke @s from rvn:revenant/root
advancement grant @s only rvn:revenant/root
