# Remet les scores du Revenant à leur état de départ et vide l'arbre (points rendus puis retirés au prochain choix).
function rvn:legion/dismiss
function rvn:origin/gained
scoreboard players set @s rvn.emp 0
scoreboard players set @s rvn.bank 0
tag @s remove rvn.l4
tag @s remove rvn.l5
tag @s remove rvn.l6
tag @s remove rvn.l7
scoreboard players set @s rvn.respec 2
