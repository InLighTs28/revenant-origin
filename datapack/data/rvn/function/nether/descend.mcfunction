# rvn:nether/descend — depuis les Confins, vers la Vallée des âmes la plus proche de son dernier passage.
# Deux passes : la première vise de loin, la seconde repart du point visé (de près, la mesure est fine).
function rvn:bound/set_n
execute store result storage rvn:tmp tri.id int 1 run scoreboard players get @s rvn.id
data modify storage rvn:tmp tri.x set value 0
data modify storage rvn:tmp tri.z set value 0
function rvn:nether/start with storage rvn:tmp tri
scoreboard players set #tri_ok rvn.tmp 1
function rvn:nether/tri
execute if score #tri_ok rvn.tmp matches 0 run return run function rvn:nether/lost
data modify storage rvn:tmp tri.x set from storage rvn:tmp tri.tx
data modify storage rvn:tmp tri.z set from storage rvn:tmp tri.tz
function rvn:nether/tri
execute if score #tri_ok rvn.tmp matches 0 run return run function rvn:nether/lost
function rvn:nether/land with storage rvn:tmp tri
execute at @s unless biome ~ ~ ~ minecraft:soul_sand_valley run function rvn:nether/land_near with storage rvn:tmp tri
function rvn:nether/arrived
