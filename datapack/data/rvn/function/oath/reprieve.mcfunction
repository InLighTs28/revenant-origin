# rvn:oath/reprieve — en tant que le Gardien : un allié à 12 blocs sous 3 cœurs (6 PV) ?
# 5 âmes portées, et il tient debout. Chaque allié ne peut être sauvé qu'une fois par minute.
execute unless score @s rvn.souls matches 5.. run return 0
execute as @a[distance=0.1..12] store result score @s rvn.hp run data get entity @s Health
execute as @a[distance=0.1..12,scores={rvn.hp=..6}] unless score @s rvn.rpcd matches 1.. run tag @s add rvn.save
tag @a[tag=rvn.save,limit=1,sort=nearest] add rvn.saved
tag @a remove rvn.save
execute unless entity @a[tag=rvn.saved] run return 0
scoreboard players remove @s rvn.souls 5
effect give @a[tag=rvn.saved] minecraft:regeneration 5 1
effect give @a[tag=rvn.saved] minecraft:resistance 3 1
scoreboard players set @a[tag=rvn.saved] rvn.rpcd 1200
execute as @a[tag=rvn.saved] at @s run particle minecraft:soul_fire_flame ~ ~1 ~ 0.4 0.8 0.4 0.03 25
execute as @a[tag=rvn.saved] at @s run playsound minecraft:item.totem.use player @a ~ ~ ~ 0.4 1.6
title @a[tag=rvn.saved] actionbar {"translate":"rvn.msg.reprieved","fallback":"A Revenant holds you back from death.","color":"#6FECDE"}
tag @a remove rvn.saved
advancement grant @s only rvn:revenant/reprieve
