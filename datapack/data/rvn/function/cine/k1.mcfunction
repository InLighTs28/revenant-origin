# Éveil (3 s) : le cœur s'arrête, le monde s'éteint, on est arraché.
execute if score @s rvn.cine matches 1 run effect give @s minecraft:darkness 6 0 true
execute if score @s rvn.cine matches 1 run effect give @s minecraft:slowness 4 6 true
execute if score @s rvn.cine matches 1 run title @s times 10 40 10
execute if score @s rvn.cine matches 1 run title @s title ""
execute if score @s rvn.cine matches 1 run title @s subtitle {"translate":"rvn.cine.stop","fallback":"Your heart stops.","color":"gray","italic":true}
execute if score @s rvn.cine matches 1 run playsound minecraft:entity.warden.heartbeat player @s ~ ~ ~ 1 0.7
execute if score @s rvn.cine matches 12 run playsound minecraft:entity.warden.heartbeat player @s ~ ~ ~ 0.8 0.6
execute if score @s rvn.cine matches 26 run playsound minecraft:entity.warden.heartbeat player @s ~ ~ ~ 0.5 0.5
execute if score @s rvn.cine matches 30 run title @s subtitle {"translate":"rvn.cine.hold","fallback":"...but something will not let you go.","color":"dark_aqua","italic":true}
execute if score @s rvn.cine matches 30 run title @s title ""
execute if score @s rvn.cine matches 30..55 at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.4 0.8 0.4 0.02 4
execute if score @s rvn.cine matches 45 run playsound minecraft:block.chain.break player @s ~ ~ ~ 1 0.5
execute if score @s rvn.cine matches 45 run effect give @s minecraft:blindness 3 0 true
execute if score @s rvn.cine matches 50 run playsound minecraft:entity.allay.death player @s ~ ~ ~ 1 0.4
execute if score @s rvn.cine matches 60 run function rvn:awaken/turn
