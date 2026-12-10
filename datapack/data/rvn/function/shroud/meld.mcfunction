# rvn:shroud/meld — le Revenant se fond dans l'ombre.
scoreboard players set @s rvn.meld 120
execute if entity @s[tag=rvn.p_wraith] run scoreboard players set @s rvn.meld 200
tag @s add rvn.melded
effect give @s minecraft:invisibility 10 0 true
execute if entity @s[tag=rvn.p_phantom] run effect give @s minecraft:speed 10 1 true
particle minecraft:large_smoke ~ ~1 ~ 0.3 0.7 0.3 0.02 30
particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.7 0.3 0.02 12
playsound minecraft:entity.phantom.flap player @a ~ ~ ~ 0.7 0.6
