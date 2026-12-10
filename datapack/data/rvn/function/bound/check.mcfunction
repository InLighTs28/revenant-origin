# rvn:bound/check — chaque tick : a-t-il changé de monde SANS nous (donc par un portail) ?
# rvn.dimc : 0 Overworld, 1 Nether, 2 End, 3 Confins, 4 un autre monde. Le tag rvn.vtp = « c'est nous ».
scoreboard players set #d rvn.tmp 4
execute if dimension minecraft:overworld run scoreboard players set #d rvn.tmp 0
execute if dimension minecraft:the_nether run scoreboard players set #d rvn.tmp 1
execute if dimension minecraft:the_end run scoreboard players set #d rvn.tmp 2
execute if dimension rvn:ashen_reach run scoreboard players set #d rvn.tmp 3
execute unless score @s rvn.dimc matches 0.. run scoreboard players operation @s rvn.dimc = #d rvn.tmp
execute if entity @s[tag=rvn.vtp] run scoreboard players operation @s rvn.dimc = #d rvn.tmp
tag @s remove rvn.vtp
execute if score @s rvn.dimc = #d rvn.tmp run return 0
execute if score @s rvn.dimc matches 3 run return run scoreboard players operation @s rvn.dimc = #d rvn.tmp
execute if score #d rvn.tmp matches 3 run return run scoreboard players operation @s rvn.dimc = #d rvn.tmp
function rvn:bound/reject
