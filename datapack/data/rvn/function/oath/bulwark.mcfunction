# rvn:oath/bulwark — un bouclier pour tous les joueurs proches (5 âmes portées).
scoreboard players remove @s rvn.souls 5
effect give @a[distance=..8] minecraft:absorption 10 1
effect give @a[distance=..8] minecraft:resistance 5 0
execute as @a[distance=..8] at @s run particle minecraft:soul_fire_flame ~ ~1 ~ 0.4 0.7 0.4 0.02 15
particle minecraft:sculk_soul ~ ~0.2 ~ 4 0.1 4 0.01 60
playsound minecraft:block.beacon.power_select player @a ~ ~ ~ 0.8 1.4
