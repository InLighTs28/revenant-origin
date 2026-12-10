# rvn:veil/to_domain — téléporte devant l'Autel. Domaine n°id : x = id × 4096, z = 0.
execute store result storage rvn:tmp dom.x int 4096 run scoreboard players get @s rvn.id
function rvn:veil/to_domain_m with storage rvn:tmp dom
scoreboard players set @s rvn.rtick 0
playsound minecraft:ambient.soul_sand_valley.additions player @s ~ ~ ~ 1 0.5
effect give @s minecraft:darkness 2 0 true
advancement grant @s only rvn:revenant/crossing
execute unless entity @s[tag=rvn.altar_built] run effect give @s minecraft:resistance 2 4 true
