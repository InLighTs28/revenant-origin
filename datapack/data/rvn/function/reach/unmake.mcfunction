# rvn:reach/unmake — toutes les secondes, dans les Confins : les vivants (pas les morts-vivants) se défont.
execute as @e[distance=..96,type=!minecraft:player,type=!#minecraft:undead,tag=!rvn.shadow] if data entity @s Health at @s run function rvn:reach/unmake_one
