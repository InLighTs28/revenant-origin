# rvn:spirit/expel — un coup mortel : on ne meurt pas, on est rejeté dans les Confins.
function rvn:origin/respawned
function rvn:legion/dismiss
effect clear @s
effect give @s minecraft:instant_health 1 1 true
effect give @s minecraft:fire_resistance 10 0 true
effect give @s minecraft:slow_falling 5 0 true
# le point de retour « là où j'étais » = le dernier endroit sûr (pas l'endroit de la mort : lave, vide...)
execute store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
execute unless dimension rvn:ashen_reach run function rvn:spirit/keep_safe with storage rvn:tmp id
function rvn:veil/to_domain
scoreboard players set @s rvn.reform 600
title @s times 10 60 20
title @s title {"translate":"rvn.msg.expel_t","fallback":"Undone","color":"dark_aqua"}
title @s subtitle {"translate":"rvn.msg.expel_s","fallback":"Your form unravels into the Ashen Reach.","color":"gray"}
playsound minecraft:entity.allay.death player @s ~ ~ ~ 1 0.5
particle minecraft:sculk_soul ~ ~1 ~ 0.4 0.8 0.4 0.05 40
advancement grant @s only rvn:revenant/expelled
scoreboard players set @s rvn.undone 40
