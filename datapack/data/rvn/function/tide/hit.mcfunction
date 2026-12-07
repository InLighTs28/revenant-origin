# rvn:tide/hit — un coup porté : +1 charge (max 3) pendant 4 s, et la Carapace se remplit.
# Appelée par rvn:dark_tide (apoli:self_action_on_hit).
scoreboard players add @s rvn.tide 1
execute if score @s rvn.tide matches 4.. run scoreboard players set @s rvn.tide 3
scoreboard players set @s rvn.tidet 80
# Carapace (nœud de la Voie du Fer) : +1,5 PV de réserve par coup, ×2 avec la clé « Indestructible ».
execute if entity @s[tag=rvn.p_shell] run scoreboard players add @s rvn.shell 15
execute if entity @s[tag=rvn.p_indes] run scoreboard players add @s rvn.shell 15
execute unless entity @s[tag=rvn.p_indes] if score @s rvn.shell matches 81.. run scoreboard players set @s rvn.shell 80
execute if score @s rvn.shell matches 161.. run scoreboard players set @s rvn.shell 160
