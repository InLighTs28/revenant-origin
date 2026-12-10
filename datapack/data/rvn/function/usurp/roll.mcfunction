# rvn:usurp/roll — en tant que la CIBLE. Chances (%) = 100 − 1,2 × PV max − 3 × armure (entre 15 et 95).
# Durée (ticks) = 600 − 4 × PV max − 10 × armure (au moins 100 = 5 s).
execute store result score #hp rvn.tmp run attribute @s minecraft:generic.max_health get
execute store result score #ar rvn.tmp run attribute @s minecraft:generic.armor get
scoreboard players set #ch rvn.tmp 1000
scoreboard players operation #t1 rvn.tmp = #hp rvn.tmp
scoreboard players set #k rvn.tmp 12
scoreboard players operation #t1 rvn.tmp *= #k rvn.tmp
scoreboard players operation #ch rvn.tmp -= #t1 rvn.tmp
scoreboard players operation #t1 rvn.tmp = #ar rvn.tmp
scoreboard players set #k rvn.tmp 30
scoreboard players operation #t1 rvn.tmp *= #k rvn.tmp
scoreboard players operation #ch rvn.tmp -= #t1 rvn.tmp
scoreboard players set #k rvn.tmp 10
scoreboard players operation #ch rvn.tmp /= #k rvn.tmp
execute if score #ch rvn.tmp matches ..14 run scoreboard players set #ch rvn.tmp 15
execute if score #ch rvn.tmp matches 96.. run scoreboard players set #ch rvn.tmp 95
scoreboard players set #du rvn.tmp 600
scoreboard players operation #t1 rvn.tmp = #hp rvn.tmp
scoreboard players set #k rvn.tmp 4
scoreboard players operation #t1 rvn.tmp *= #k rvn.tmp
scoreboard players operation #du rvn.tmp -= #t1 rvn.tmp
scoreboard players operation #t1 rvn.tmp = #ar rvn.tmp
scoreboard players set #k rvn.tmp 10
scoreboard players operation #t1 rvn.tmp *= #k rvn.tmp
scoreboard players operation #du rvn.tmp -= #t1 rvn.tmp
execute if score #du rvn.tmp matches ..99 run scoreboard players set #du rvn.tmp 100
execute store result score #r rvn.tmp run random value 1..100
scoreboard players set @s rvn.uok 0
execute if score #r rvn.tmp <= #ch rvn.tmp run scoreboard players set @s rvn.uok 1
scoreboard players operation #ds rvn.tmp = #du rvn.tmp
scoreboard players set #k rvn.tmp 20
scoreboard players operation #ds rvn.tmp /= #k rvn.tmp
