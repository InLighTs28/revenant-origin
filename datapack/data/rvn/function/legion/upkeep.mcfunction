# rvn:legion/upkeep — toutes les 10 s : 1 âme portée par ombre active. Sans âmes, la Légion se défait.
scoreboard players operation #me rvn.tmp = @s rvn.id
scoreboard players set #n rvn.tmp 0
execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run scoreboard players add #n rvn.tmp 1
execute if score #n rvn.tmp matches 0 run return 0
execute if score @s rvn.souls < #n rvn.tmp run return run function rvn:legion/dismiss
scoreboard players operation @s rvn.souls -= #n rvn.tmp
