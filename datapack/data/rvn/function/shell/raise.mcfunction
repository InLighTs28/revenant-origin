# rvn:shell/raise — la réserve devient de l'absorption (4 PV par niveau d'effet) pendant 4 s.
effect clear @s minecraft:absorption
execute if score @s rvn.shell matches ..40 run effect give @s minecraft:absorption 4 0
execute if score @s rvn.shell matches 41..80 run effect give @s minecraft:absorption 4 1
execute if score @s rvn.shell matches 81..120 run effect give @s minecraft:absorption 4 2
execute if score @s rvn.shell matches 121.. run effect give @s minecraft:absorption 4 3
scoreboard players set @s rvn.shell 0
scoreboard players set @s rvn.shellt 80
playsound minecraft:item.armor.equip_netherite player @a ~ ~ ~ 1 0.6
particle minecraft:sculk_soul ~ ~1 ~ 0.5 0.8 0.5 0.02 20
