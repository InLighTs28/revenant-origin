# rvn:shroud/unmeld — fin du Fondu (temps écoulé, ou premier coup porté).
tag @s remove rvn.melded
scoreboard players set @s rvn.meld 0
effect clear @s minecraft:invisibility
execute if entity @s[tag=rvn.p_phantom] run effect clear @s minecraft:speed
particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.7 0.3 0.04 10
