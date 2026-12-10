# rvn:call/betray — un faux nom : le cercle se retourne contre l'invocateur, son âme est due.
tag @a[tag=rvn.caller] add rvn.forfeit
effect give @a[tag=rvn.caller] minecraft:glowing 60 0
effect give @a[tag=rvn.caller] minecraft:weakness 15 1
effect give @a[tag=rvn.caller] minecraft:slowness 6 1
tellraw @a[tag=rvn.caller] [{"translate":"rvn.call.wrong","fallback":"That was not its name. Nothing binds it now, and it is looking at you.","color":"dark_red","italic":true}]
title @s actionbar {"translate":"rvn.call.free","fallback":"Unbound. Their soul is yours for one minute.","color":"dark_red"}
scoreboard players set @s rvn.forft 1200
tag @a remove rvn.caller
