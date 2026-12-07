# rvn:oath/tick — chaque tick, pour tout le monde.
# Pacte : les kills des alliés proches nourrissent le Gardien. rvn.mk compte les créatures tuées.
execute as @a[tag=rvn.p_pact] at @s run function rvn:oath/pact
scoreboard players reset @a rvn.mk
# Toutes les 10 ticks : Sursis. Toutes les 40 : Lanterne et Ombres gardiennes. Toutes les 200 : Phare.
execute store result score #ot rvn.tmp run time query gametime
scoreboard players operation #o10 rvn.tmp = #ot rvn.tmp
scoreboard players set #10 rvn.tmp 10
scoreboard players operation #o10 rvn.tmp %= #10 rvn.tmp
execute if score #o10 rvn.tmp matches 0 run scoreboard players remove @a[scores={rvn.rpcd=1..}] rvn.rpcd 10
execute if score #o10 rvn.tmp matches 0 as @a[tag=rvn.p_reprieve] at @s run function rvn:oath/reprieve
scoreboard players operation #o40 rvn.tmp = #ot rvn.tmp
scoreboard players operation #o40 rvn.tmp %= #40 rvn.tmp
execute if score #o40 rvn.tmp matches 0 as @a[tag=rvn.p_lantern] at @s run effect give @e[type=#rvn:hostile,distance=..16] minecraft:glowing 3 0 true
execute if score #o40 rvn.tmp matches 0 as @e[tag=rvn.shadow,tag=rvn.guard] at @s run effect give @a[distance=..5] minecraft:resistance 3 0 true
scoreboard players set #200 rvn.tmp 200
scoreboard players operation #o200 rvn.tmp = #ot rvn.tmp
scoreboard players operation #o200 rvn.tmp %= #200 rvn.tmp
execute if score #o200 rvn.tmp matches 0 as @a[tag=rvn.p_beacon] at @s run effect give @a[distance=0.1..8] minecraft:regeneration 5 0 true
