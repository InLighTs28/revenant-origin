# rvn:shell/tick — fenêtre de 4 s et recharge de 12 s.
execute if score @s rvn.shellcd matches 1.. run scoreboard players remove @s rvn.shellcd 1
execute if score @s rvn.shellt matches 1.. run scoreboard players remove @s rvn.shellt 1
execute if score @s rvn.shellt matches 1 run scoreboard players set @s rvn.shellcd 240
