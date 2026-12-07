# rvn:souls/clamp — limite portée = 50 + 50 × Emprise. Le surplus s'échappe.
scoreboard players operation @s rvn.cap = @s rvn.emp
scoreboard players add @s rvn.cap 1
scoreboard players set #50 rvn.tmp 50
scoreboard players operation @s rvn.cap *= #50 rvn.tmp
execute if score @s rvn.souls > @s rvn.cap run title @s actionbar {"translate":"rvn.msg.full","fallback":"You cannot carry more souls. Bank them at your Altar.","color":"dark_aqua"}
execute if score @s rvn.souls > @s rvn.cap run scoreboard players operation @s rvn.souls = @s rvn.cap
