# Arrivée dans les Confins (4 s) : aveuglé dans le ciel, le parvis se bâtit, on est posé, la caméra tourne.
execute if score @s rvn.cine matches 1 run effect give @s minecraft:blindness 2 0 true
execute if score @s rvn.cine matches 1 run effect give @s minecraft:slow_falling 2 0 true
execute if score @s rvn.cine matches 10 unless entity @s[tag=rvn.altar_built] run function rvn:domain/build {w:"altar"}
execute if score @s rvn.cine matches 14 run function rvn:reach/land
execute if score @s rvn.cine matches 15 run title @s times 15 50 20
execute if score @s rvn.cine matches 15 unless entity @s[tag=rvn.awakening] run title @s title {"translate":"rvn.cine.reach","fallback":"THE ASHEN REACH","color":"#9FE8DE"}
execute if score @s rvn.cine matches 15 unless entity @s[tag=rvn.awakening] run title @s subtitle {"translate":"rvn.cine.reach_s","fallback":"Where the refused wait.","color":"gray","italic":true}
execute if score @s rvn.cine matches 15 if entity @s[tag=rvn.awakening] run title @s title {"translate":"rvn.cine.awake","fallback":"REVENANT","color":"#9FE8DE","bold":true}
execute if score @s rvn.cine matches 15 if entity @s[tag=rvn.awakening] run title @s subtitle {"translate":"rvn.cine.awake_s","fallback":"Death would not have you.","color":"gray","italic":true}
execute if score @s rvn.cine matches 15 run playsound minecraft:block.respawn_anchor.set_spawn player @s ~ ~ ~ 1 0.5
execute if score @s rvn.cine matches 15..74 run tp @s ~ ~ ~ ~1 ~-0.4
execute if score @s rvn.cine matches 15..60 at @s run particle minecraft:soul_fire_flame ~ ~1 ~ 1.6 1.2 1.6 0 2
execute if score @s rvn.cine matches 40 at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.6 1 0.6 0.08 50
execute if score @s rvn.cine matches 40 run playsound minecraft:entity.warden.emerge player @s ~ ~ ~ 0.6 1.2
execute if score @s rvn.cine matches 80 run function rvn:cine/end4
