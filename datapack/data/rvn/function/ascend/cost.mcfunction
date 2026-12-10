# rvn:ascend/cost — #cost = 400 + 100 × rang actuel.
scoreboard players set #100 rvn.tmp 100
scoreboard players operation #cost rvn.tmp = @s rvn.asc
scoreboard players operation #cost rvn.tmp *= #100 rvn.tmp
scoreboard players add #cost rvn.tmp 400
