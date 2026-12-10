# rvn:nether/tri — depuis P = (tri.x, tri.z) : trois distances (P, P + 128 x, P + 128 z) → cible (tri.tx, tri.tz).
# a = (d0² − d1² + 128²) / 256, b = (d0² − d2² + 128²) / 256.
execute store result score #x0 rvn.tmp run data get storage rvn:tmp tri.x
execute store result score #z0 rvn.tmp run data get storage rvn:tmp tri.z
scoreboard players operation #x1 rvn.tmp = #x0 rvn.tmp
scoreboard players add #x1 rvn.tmp 128
scoreboard players operation #z2 rvn.tmp = #z0 rvn.tmp
scoreboard players add #z2 rvn.tmp 128
execute store result storage rvn:tmp tri.x1 int 1 run scoreboard players get #x1 rvn.tmp
execute store result storage rvn:tmp tri.z2 int 1 run scoreboard players get #z2 rvn.tmp
scoreboard players set #d0 rvn.tmp -1
scoreboard players set #d1 rvn.tmp -1
scoreboard players set #d2 rvn.tmp -1
function rvn:nether/probe with storage rvn:tmp tri
execute if score #d0 rvn.tmp matches ..-1 run return run scoreboard players set #tri_ok rvn.tmp 0
execute if score #d1 rvn.tmp matches ..-1 run return run scoreboard players set #tri_ok rvn.tmp 0
execute if score #d2 rvn.tmp matches ..-1 run return run scoreboard players set #tri_ok rvn.tmp 0
scoreboard players operation #d0 rvn.tmp *= #d0 rvn.tmp
scoreboard players operation #d1 rvn.tmp *= #d1 rvn.tmp
scoreboard players operation #d2 rvn.tmp *= #d2 rvn.tmp
scoreboard players set #k rvn.tmp 256
scoreboard players operation #a rvn.tmp = #d0 rvn.tmp
scoreboard players operation #a rvn.tmp -= #d1 rvn.tmp
scoreboard players add #a rvn.tmp 16384
scoreboard players operation #a rvn.tmp /= #k rvn.tmp
scoreboard players operation #b rvn.tmp = #d0 rvn.tmp
scoreboard players operation #b rvn.tmp -= #d2 rvn.tmp
scoreboard players add #b rvn.tmp 16384
scoreboard players operation #b rvn.tmp /= #k rvn.tmp
scoreboard players operation #a rvn.tmp += #x0 rvn.tmp
scoreboard players operation #b rvn.tmp += #z0 rvn.tmp
execute store result storage rvn:tmp tri.tx int 1 run scoreboard players get #a rvn.tmp
execute store result storage rvn:tmp tri.tz int 1 run scoreboard players get #b rvn.tmp
