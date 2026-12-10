# rvn:cine/tick — un tick de la cinématique en cours.
scoreboard players add @s rvn.cine 1
execute if score @s rvn.cinek matches 1 run return run function rvn:cine/k1
execute if score @s rvn.cinek matches 3 run return run function rvn:cine/k3
execute if score @s rvn.cinek matches 4 run return run function rvn:cine/k4
