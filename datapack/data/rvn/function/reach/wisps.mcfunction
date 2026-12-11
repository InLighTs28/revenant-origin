# rvn:reach/wisps — chaque seconde, Revenant dans les Confins : vieillir, dériver, apparaître.
execute as @e[type=minecraft:marker,tag=rvn.wisp,distance=..64] at @s run function rvn:reach/wisp_age
execute store result score #w rvn.tmp if entity @e[type=minecraft:marker,tag=rvn.wisp,distance=..40]
execute if score #w rvn.tmp matches 3.. run return 0
execute store result score #r rvn.tmp run random value 0..3
execute unless score #r rvn.tmp matches 0 run return 0
summon minecraft:marker ~ ~ ~ {Tags:["rvn.wisp","rvn.wisp_new"]}
execute as @e[type=minecraft:marker,tag=rvn.wisp_new] run spreadplayers ~ ~ 4 22 false @s
execute as @e[type=minecraft:marker,tag=rvn.wisp_new] at @s run tp @s ~ ~1.3 ~
tag @e[type=minecraft:marker,tag=rvn.wisp_new] remove rvn.wisp_new
