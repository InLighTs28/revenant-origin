# Invoqué (1,5 s) : on surgit du feu.
execute if score @s rvn.cine matches 1 run title @s times 5 30 15
execute if score @s rvn.cine matches 1 run title @s title {"translate":"rvn.cine.called","fallback":"SUMMONED","color":"#9FE8DE","bold":true}
execute if score @s rvn.cine matches 1..20 at @s run particle minecraft:soul_fire_flame ~ ~0.2 ~ 0.5 0.1 0.5 0.06 6
execute if score @s rvn.cine matches 1..20 at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.9 0.3 0.04 3
execute if score @s rvn.cine matches 30 run scoreboard players set @s rvn.cinek 0
