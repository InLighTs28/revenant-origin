# rvn:name/shape {k} — la forme du nom : 1 = court, 2 = long, 10..13 = teinte. Gratuit.
$scoreboard players set #k rvn.tmp $(k)
execute if score #k rvn.tmp matches 1 run scoreboard players set @s rvn.nlen 4
execute if score #k rvn.tmp matches 2 run scoreboard players set @s rvn.nlen 7
execute if score #k rvn.tmp matches 10..13 run scoreboard players operation @s rvn.nhue = #k rvn.tmp
execute if score #k rvn.tmp matches 10..13 run scoreboard players remove @s rvn.nhue 10
function rvn:altar/menu
