# rvn:echo/tick — en tant que chaque écho, chaque tick : il flotte, puis se disperse.
scoreboard players remove @s rvn.et 1
particle minecraft:soul_fire_flame ~ ~ ~ 0.12 0.35 0.12 0.005 1
execute if score @s rvn.ecls matches 4.. run particle minecraft:sculk_soul ~ ~0.3 ~ 0.3 0.5 0.3 0.01 2
execute if score @s rvn.et matches ..0 run kill @s
