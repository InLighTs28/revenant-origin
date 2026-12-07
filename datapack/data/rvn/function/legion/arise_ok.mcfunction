# rvn:legion/arise_ok — l'ombre se relève et rejoint l'Ossuaire.
execute if score #c rvn.tmp matches 1 run scoreboard players add @s rvn.o1 1
execute if score #c rvn.tmp matches 2 run scoreboard players add @s rvn.o2 1
execute if score #c rvn.tmp matches 3 run scoreboard players add @s rvn.o3 1
# Légendaire : une seule fois par monde (#l<c> rvn.world), et +1 point de Voie.
execute if score #c rvn.tmp matches 4 run scoreboard players set #l4 rvn.world 1
execute if score #c rvn.tmp matches 4 run tag @s add rvn.l4
execute if score #c rvn.tmp matches 4 run scoreboard players add @s rvn.sppend 1
execute if score #c rvn.tmp matches 5 run scoreboard players set #l5 rvn.world 1
execute if score #c rvn.tmp matches 5 run tag @s add rvn.l5
execute if score #c rvn.tmp matches 5 run scoreboard players add @s rvn.sppend 1
execute if score #c rvn.tmp matches 6 run scoreboard players set #l6 rvn.world 1
execute if score #c rvn.tmp matches 6 run tag @s add rvn.l6
execute if score #c rvn.tmp matches 6 run scoreboard players add @s rvn.sppend 1
execute if score #c rvn.tmp matches 7 run scoreboard players set #l7 rvn.world 1
execute if score #c rvn.tmp matches 7 run tag @s add rvn.l7
execute if score #c rvn.tmp matches 7 run scoreboard players add @s rvn.sppend 1
execute at @e[tag=rvn.esel] run particle minecraft:sculk_soul ~ ~ ~ 0.4 0.8 0.4 0.05 40 force
execute at @e[tag=rvn.esel] run particle minecraft:reverse_portal ~ ~ ~ 0.3 0.6 0.3 0.1 30 force
playsound minecraft:entity.warden.emerge player @a ~ ~ ~ 0.5 1.6
title @s actionbar {"translate":"rvn.msg.arise","fallback":"Rise.","color":"dark_purple","bold":true}
kill @e[tag=rvn.esel]
advancement grant @s only rvn:revenant/arise
execute if score #c rvn.tmp matches 4.. run advancement grant @s only rvn:revenant/legend
