# rvn:ascend/try — bouton de l'Autel. Seulement après l'Emprise V.
execute unless score @s rvn.emp matches 5.. run return run tellraw @s {"translate":"rvn.asc.locked","fallback":"Only an absolute Dominion can rise further.","color":"dark_gray"}
function rvn:ascend/cost
execute if score @s rvn.bank < #cost rvn.tmp run return run tellraw @s {"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}
scoreboard players operation @s rvn.bank -= #cost rvn.tmp
scoreboard players add @s rvn.asc 1
function rvn:ascend/apply
title @s title {"translate":"rvn.asc.title","fallback":"Ascension","color":"aqua"}
title @s subtitle [{"translate":"rvn.asc.rank","fallback":"Rank %s","color":"gray","with":[{"score":{"name":"@s","objective":"rvn.asc"},"color":"white"}]}]
function rvn:ascend/titles
playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 0.8 0.5
particle minecraft:soul_fire_flame ~ ~1 ~ 0.6 1.2 0.6 0.04 80
particle minecraft:end_rod ~ ~1 ~ 0.4 1 0.4 0.02 20
function rvn:altar/menu
advancement grant @s only rvn:revenant/ascend
