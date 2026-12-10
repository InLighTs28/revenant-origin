# rvn:tide/tick — décompte des charges et aura à 3 charges.
execute if score @s rvn.tidet matches 1.. run scoreboard players remove @s rvn.tidet 1
execute if score @s rvn.tidet matches 0 run scoreboard players set @s rvn.tide 0
execute unless score @s rvn.tide matches 3 run return 0
effect give @s minecraft:speed 1 0 true
particle minecraft:ash ~ ~1 ~ 1.6 0.6 1.6 0 6
# Une fois par seconde (le temps du monde modulo 20) : l'aura blesse.
execute store result score #t rvn.tmp run time query gametime
scoreboard players operation #t rvn.tmp %= #20 rvn.tmp
execute unless score #t rvn.tmp matches 0 run return 0
tag @s add rvn.caster
execute if score @s rvn.emp matches 5.. as @e[type=#rvn:hostile,distance=..6] run damage @s 2 rvn:soul_tide by @p[tag=rvn.caster]
execute unless score @s rvn.emp matches 5.. as @e[type=#rvn:hostile,distance=..4] run damage @s 2 rvn:soul_tide by @p[tag=rvn.caster]
tag @s remove rvn.caster
particle minecraft:sculk_soul ~ ~0.2 ~ 2 0.1 2 0.01 12
