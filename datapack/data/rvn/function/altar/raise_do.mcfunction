# rvn:altar/raise_do {cost}
$scoreboard players remove @s rvn.bank $(cost)
scoreboard players add @s rvn.emp 1
# Chaque palier donne 2 points de Voie (versés par le pouvoir rvn:skill_points).
scoreboard players add @s rvn.sppend 2
# Palier 2 : le Seuil s'ouvre, le Revenant peut prêter serment (rvn_oath.py).
execute if score @s rvn.emp matches 2 unless entity @s[tag=rvn.oathed] run function rvn:oath/threshold
execute if score @s rvn.emp matches 1 run title @s subtitle {"translate":"rvn.tier.1","fallback":"Ash Lord","color":"gold"}
execute if score @s rvn.emp matches 2 run title @s subtitle {"translate":"rvn.tier.2","fallback":"Jailer","color":"gold"}
execute if score @s rvn.emp matches 3 run title @s subtitle {"translate":"rvn.tier.3","fallback":"Judge","color":"gold"}
execute if score @s rvn.emp matches 4 run title @s subtitle {"translate":"rvn.tier.4","fallback":"Soulsmith","color":"gold"}
execute if score @s rvn.emp matches 5 run title @s subtitle {"translate":"rvn.tier.5","fallback":"Final Reign","color":"gold"}
title @s title {"translate":"rvn.msg.dominion","fallback":"Dominion","color":"gray"}
playsound minecraft:block.end_portal.spawn player @s ~ ~ ~ 0.5 0.6
particle minecraft:soul_fire_flame ~ ~1 ~ 1 1 1 0.05 60
function rvn:altar/menu
execute if score @s rvn.emp matches 1.. run advancement grant @s only rvn:revenant/dom1
execute if score @s rvn.emp matches 2.. run advancement grant @s only rvn:revenant/dom2
execute if score @s rvn.emp matches 3.. run advancement grant @s only rvn:revenant/dom3
execute if score @s rvn.emp matches 4.. run advancement grant @s only rvn:revenant/dom4
execute if score @s rvn.emp matches 5.. run advancement grant @s only rvn:revenant/dom5
