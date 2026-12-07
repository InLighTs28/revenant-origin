# rvn:echo/spawn — en tant que la VICTIME, à sa position (pouvoir rvn:souls, entrée « echo »).
# #k = id du Revenant tueur (posé juste avant par l'acteur). On décide la classe d'ombre.
scoreboard players set #c rvn.tmp 0
execute if entity @s[type=#rvn:class_soldier] run scoreboard players set #c rvn.tmp 1
execute if entity @s[type=#rvn:class_tracker] run scoreboard players set #c rvn.tmp 2
execute if entity @s[type=#rvn:class_colossus] run scoreboard players set #c rvn.tmp 3
execute if entity @s[type=minecraft:wither] unless score #l4 rvn.world matches 1 run scoreboard players set #c rvn.tmp 4
execute if entity @s[type=minecraft:warden] unless score #l5 rvn.world matches 1 run scoreboard players set #c rvn.tmp 5
execute if entity @s[type=minecraft:elder_guardian] unless score #l6 rvn.world matches 1 run scoreboard players set #c rvn.tmp 6
execute if entity @s[type=minecraft:ender_dragon] unless score #l7 rvn.world matches 1 run scoreboard players set #c rvn.tmp 7
# Pas de classe (un mouton, un villageois...) : pas d'écho. Les animaux n'ont pas d'ombre digne d'une Légion.
execute if score #c rvn.tmp matches 0 run return 0
summon minecraft:marker ~ ~1 ~ {Tags:["rvn.echo","rvn.enew"]}
scoreboard players operation @e[type=minecraft:marker,tag=rvn.enew] rvn.ecls = #c rvn.tmp
scoreboard players operation @e[type=minecraft:marker,tag=rvn.enew] rvn.eown = #k rvn.tmp
scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.et 120
scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.etry 3
# Près d'un catalyseur de sculk, l'écho dure deux fois plus longtemps (le sculk se nourrit des morts).
execute if block ~ ~-1 ~ minecraft:sculk_catalyst run scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.et 240
tag @e[type=minecraft:marker,tag=rvn.enew] remove rvn.enew
