# rvn:oath/step — un pas à travers le voile, droit devant (à l'horizontale).
# On cherche le premier bloc qui gêne ; on s'arrête juste avant : jamais à travers un mur
# (en multijoueur, personne ne doit pouvoir entrer chez les autres en passant le voile).
execute unless entity @s[tag=rvn.p_mist] unless score @s rvn.souls matches 1.. run return run title @s actionbar {"translate":"rvn.msg.step_poor","fallback":"The veil asks for a soul.","color":"#E0B054"}
scoreboard players set #max rvn.tmp 8
execute if entity @s[tag=rvn.p_mist] run scoreboard players set #max rvn.tmp 14
scoreboard players set #blk rvn.tmp 0
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^1 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 1
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^1 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 1
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^2 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 2
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^2 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 2
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^3 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 3
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^3 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 3
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^4 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 4
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^4 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 4
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^5 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 5
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^5 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 5
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^6 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 6
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^6 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 6
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^7 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 7
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^7 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 7
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^8 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 8
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^8 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 8
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^9 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 9
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^9 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 9
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^10 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 10
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^10 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 10
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^11 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 11
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^11 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 11
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^12 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 12
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^12 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 12
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^13 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 13
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^13 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 13
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^14 unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp 14
execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^14 unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp 14
# Cible = juste avant le blocage, ou la portée maximale.
scoreboard players operation #tgt rvn.tmp = #max rvn.tmp
execute if score #blk rvn.tmp matches 1.. if score #blk rvn.tmp <= #max rvn.tmp run scoreboard players operation #tgt rvn.tmp = #blk rvn.tmp
execute if score #blk rvn.tmp matches 1.. if score #blk rvn.tmp <= #max rvn.tmp run scoreboard players remove #tgt rvn.tmp 1
execute if score #tgt rvn.tmp matches ..0 run return run title @s actionbar {"translate":"rvn.msg.step_wall","fallback":"Something blocks the veil.","color":"#E0B054"}
particle minecraft:reverse_portal ~ ~1 ~ 0.3 0.6 0.3 0.05 25
execute unless entity @s[tag=rvn.p_mist] run scoreboard players remove @s rvn.souls 1
execute if score #tgt rvn.tmp matches 14 rotated ~ 0 positioned ^ ^ ^14 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 13 rotated ~ 0 positioned ^ ^ ^13 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 12 rotated ~ 0 positioned ^ ^ ^12 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 11 rotated ~ 0 positioned ^ ^ ^11 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 10 rotated ~ 0 positioned ^ ^ ^10 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 9 rotated ~ 0 positioned ^ ^ ^9 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 8 rotated ~ 0 positioned ^ ^ ^8 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 7 rotated ~ 0 positioned ^ ^ ^7 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 6 rotated ~ 0 positioned ^ ^ ^6 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 5 rotated ~ 0 positioned ^ ^ ^5 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 4 rotated ~ 0 positioned ^ ^ ^4 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 3 rotated ~ 0 positioned ^ ^ ^3 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 2 rotated ~ 0 positioned ^ ^ ^2 run tp @s ~ ~ ~
execute if score #tgt rvn.tmp matches 1 rotated ~ 0 positioned ^ ^ ^1 run tp @s ~ ~ ~
particle minecraft:soul ~ ~1 ~ 0.3 0.6 0.3 0.03 15
playsound minecraft:entity.enderman.teleport player @a ~ ~ ~ 0.5 0.6
