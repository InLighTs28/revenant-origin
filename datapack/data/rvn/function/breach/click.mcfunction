# rvn:breach/click — 61 = revenir dans mon monde, 63 = descendre au rivage des âmes.
execute if score @s rvn.reform matches 1.. run function rvn:breach/sealed
execute if score @s rvn.reform matches 1.. run return run scoreboard players set @s rvn.menu 0
execute if score @s rvn.menu matches 63 run function rvn:nether/descend
execute if score @s rvn.menu matches 61 run function rvn:breach/home
scoreboard players set @s rvn.menu 0
tag @s remove rvn.at_altar
tag @s add rvn.vtp
effect give @s minecraft:darkness 2 0 true
effect give @s minecraft:slow_falling 4 0 true
