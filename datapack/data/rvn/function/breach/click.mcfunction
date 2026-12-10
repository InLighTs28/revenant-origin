# rvn:breach/click — un bouton de la Brèche (rvn.menu = 61 à 64), seulement dans les Confins.
execute if score @s rvn.reform matches 1.. run function rvn:breach/sealed
execute if score @s rvn.reform matches 1.. run return run scoreboard players set @s rvn.menu 0
execute store result storage rvn:tmp br.id int 1 run scoreboard players get @s rvn.id
execute if score @s rvn.menu matches 61 run data modify storage rvn:tmp br.k set value "p"
execute if score @s rvn.menu matches 62 run data modify storage rvn:tmp br.k set value "o"
execute if score @s rvn.menu matches 63 run data modify storage rvn:tmp br.k set value "n"
execute if score @s rvn.menu matches 64 run data modify storage rvn:tmp br.k set value "e"
function rvn:breach/go with storage rvn:tmp br
scoreboard players set @s rvn.menu 0
tag @s remove rvn.at_altar
effect give @s minecraft:darkness 2 0 true
effect give @s minecraft:slow_falling 4 0 true
playsound minecraft:particle.soul_escape player @a ~ ~ ~ 1 0.5
