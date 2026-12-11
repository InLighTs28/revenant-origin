scoreboard players add @s rvn.wt 1
execute if score @s rvn.wt matches 120.. run return run kill @s
execute store result entity @s Rotation[0] float 1 run random value 0..359
execute rotated as @s if block ^ ^ ^0.7 #rvn:passable run tp @s ^ ^ ^0.7
