# rvn:reach/wisp_near — chaque tick : les lueurs proches, et la cueillette.
execute as @e[type=minecraft:marker,tag=rvn.wisp,distance=..32] at @s run particle minecraft:soul ~ ~ ~ 0.12 0.18 0.12 0.005 1
execute as @e[type=minecraft:marker,tag=rvn.wisp,distance=..32] at @s run particle minecraft:soul_fire_flame ~ ~ ~ 0.05 0.05 0.05 0 1
execute if entity @e[type=minecraft:marker,tag=rvn.wisp,distance=..1.8] run function rvn:reach/wisp_take
