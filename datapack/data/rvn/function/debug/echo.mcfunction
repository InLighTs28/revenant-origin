# rvn:debug/echo {c} — un écho à moi, 2 blocs devant (1 soldat, 2 traqueur, 3 colosse, 4-7 légendes).
scoreboard players operation #k rvn.tmp = @s rvn.id
execute positioned ^ ^ ^2 run summon minecraft:marker ~ ~1 ~ {Tags:["rvn.echo","rvn.enew"]}
$scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.ecls $(c)
scoreboard players operation @e[type=minecraft:marker,tag=rvn.enew] rvn.eown = #k rvn.tmp
scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.et 600
scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.etry 3
tag @e[type=minecraft:marker,tag=rvn.enew] remove rvn.enew
