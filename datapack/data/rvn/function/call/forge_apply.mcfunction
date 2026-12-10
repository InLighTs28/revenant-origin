# rvn:call/forge_apply — +1 dégât d'attaque par cran de Trempe d'âme.
attribute @s minecraft:generic.attack_damage modifier remove rvn:soulforged
execute store result storage rvn:tmp forge.v int 1 run scoreboard players get @s rvn.forge
execute if score @s rvn.forge matches 1.. run function rvn:call/forge_m with storage rvn:tmp forge
