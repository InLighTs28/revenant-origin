# rvn:sight/tick — toutes les 5 ticks. rvn.sight : 12 = allumée pour 3 s ; la lumière la fait redescendre.
execute if predicate rvn:dark run scoreboard players set @s rvn.sight 12
execute if dimension rvn:ashen_reach run scoreboard players set @s rvn.sight 12
execute if predicate rvn:bright if score @s rvn.sight matches 1.. run scoreboard players remove @s rvn.sight 1
scoreboard players set #s rvn.tmp 0
execute if score @s rvn.sight matches 1.. run scoreboard players set #s rvn.tmp 1
apoli:resource operation @s rvn:sight_on = #s rvn.tmp
