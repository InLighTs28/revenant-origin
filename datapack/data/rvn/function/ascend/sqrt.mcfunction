# rvn:ascend/sqrt — monte t tant que (t+1)² ≤ rang (au plus ~30 tours pour le rang 999).
scoreboard players operation #n rvn.tmp = @s rvn.asct
scoreboard players add #n rvn.tmp 1
scoreboard players operation #sq rvn.tmp = #n rvn.tmp
scoreboard players operation #sq rvn.tmp *= #n rvn.tmp
execute if score #sq rvn.tmp <= @s rvn.asc run scoreboard players add @s rvn.asct 1
execute if score #sq rvn.tmp <= @s rvn.asc run function rvn:ascend/sqrt
