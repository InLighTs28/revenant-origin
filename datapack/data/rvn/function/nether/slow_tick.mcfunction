# rvn:nether/slow_tick — toutes les 10 s, dans le Nether : hors des Vallées, il se fait ronger ; ses ombres s'y défont.
execute unless biome ~ ~ ~ minecraft:soul_sand_valley if score @s rvn.souls matches 1.. run scoreboard players remove @s rvn.souls 1
scoreboard players operation #me rvn.tmp = @s rvn.id
execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run damage @s 2 minecraft:magic
