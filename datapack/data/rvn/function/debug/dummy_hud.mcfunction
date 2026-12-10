# PV du mannequin le plus proche, dans la barre d'action (pour lire les dégâts).
execute store result score #dhp rvn.tmp run data get entity @e[type=minecraft:husk,tag=rvn.dummy,distance=..12,sort=nearest,limit=1] Health 1
title @s actionbar [{"translate":"rvn.dbg.dummy","fallback":"Dummy: %s / 100 HP","color":"gray","with":[{"score":{"name":"#dhp","objective":"rvn.tmp"},"color":"white"}]}]
