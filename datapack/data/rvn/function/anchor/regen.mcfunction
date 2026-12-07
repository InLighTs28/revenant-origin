# rvn:anchor/regen — l'Ancrage remonte, plafonné à 2000.
scoreboard players add @s rvn.anchor 2
execute if score @s rvn.anchor matches 2001.. run scoreboard players set @s rvn.anchor 2000
