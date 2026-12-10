# rvn:nether/descend — depuis les Confins, vers la Vallée des âmes la plus proche de son dernier passage.
function rvn:bound/set_n
execute store result storage rvn:tmp tri.id int 1 run scoreboard players get @s rvn.id
data modify storage rvn:tmp tri.x set value 0
data modify storage rvn:tmp tri.z set value 0
function rvn:nether/start with storage rvn:tmp tri
execute store result score #x0 rvn.tmp run data get storage rvn:tmp tri.x
execute store result score #z0 rvn.tmp run data get storage rvn:tmp tri.z
scoreboard players operation #x1 rvn.tmp = #x0 rvn.tmp
scoreboard players add #x1 rvn.tmp 64
scoreboard players operation #z2 rvn.tmp = #z0 rvn.tmp
scoreboard players add #z2 rvn.tmp 64
execute store result storage rvn:tmp tri.x1 int 1 run scoreboard players get #x1 rvn.tmp
execute store result storage rvn:tmp tri.z2 int 1 run scoreboard players get #z2 rvn.tmp
scoreboard players set #d0 rvn.tmp -1
scoreboard players set #d1 rvn.tmp -1
scoreboard players set #d2 rvn.tmp -1
function rvn:nether/probe with storage rvn:tmp tri
execute if score #d0 rvn.tmp matches ..-1 run return run function rvn:nether/lost
execute if score #d1 rvn.tmp matches ..-1 run return run function rvn:nether/lost
execute if score #d2 rvn.tmp matches ..-1 run return run function rvn:nether/lost
scoreboard players operation #d0 rvn.tmp *= #d0 rvn.tmp
scoreboard players operation #d1 rvn.tmp *= #d1 rvn.tmp
scoreboard players operation #d2 rvn.tmp *= #d2 rvn.tmp
scoreboard players set #k rvn.tmp 128
scoreboard players operation #a rvn.tmp = #d0 rvn.tmp
scoreboard players operation #a rvn.tmp -= #d1 rvn.tmp
scoreboard players add #a rvn.tmp 4096
scoreboard players operation #a rvn.tmp /= #k rvn.tmp
scoreboard players operation #b rvn.tmp = #d0 rvn.tmp
scoreboard players operation #b rvn.tmp -= #d2 rvn.tmp
scoreboard players add #b rvn.tmp 4096
scoreboard players operation #b rvn.tmp /= #k rvn.tmp
scoreboard players operation #a rvn.tmp += #x0 rvn.tmp
scoreboard players operation #b rvn.tmp += #z0 rvn.tmp
execute store result storage rvn:tmp tri.tx int 1 run scoreboard players get #a rvn.tmp
execute store result storage rvn:tmp tri.tz int 1 run scoreboard players get #b rvn.tmp
function rvn:nether/land with storage rvn:tmp tri
execute at @s unless biome ~ ~ ~ minecraft:soul_sand_valley run function rvn:nether/land_near with storage rvn:tmp tri
function rvn:nether/arrived
