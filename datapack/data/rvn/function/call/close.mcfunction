# rvn:call/close — refus ou appel expiré.
tellraw @a[tag=rvn.caller] {"translate":"rvn.call.nothing","fallback":"The fire gutters. Nothing came.","color":"dark_gray","italic":true}
tag @a remove rvn.caller
scoreboard players set @s rvn.call 0
scoreboard players set @s rvn.callt 0
kill @e[type=minecraft:marker,tag=rvn.circle]
