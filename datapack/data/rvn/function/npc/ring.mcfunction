# rvn:npc/ring — un petit appel : une sorcière (1) ou un piglin chaman (2), toujours d'un faux nom.
execute store result score @s rvn.npck run random value 1..2
scoreboard players set @s rvn.call 3
scoreboard players set @s rvn.callt 1200
playsound minecraft:block.bell.resonate player @s ~ ~ ~ 1 0.7
tellraw @s ["\n",{"translate":"rvn.call.head","fallback":"A CALL THROUGH THE VEIL","color":"#6FECDE","bold":true}]
execute if score @s rvn.npck matches 1 run tellraw @s {"translate":"rvn.call.npc1","fallback":"A hedge witch mumbles a name that is not yours. Nothing will hold you.","color":"gray"}
execute if score @s rvn.npck matches 2 run tellraw @s {"translate":"rvn.call.npc2","fallback":"A piglin shaman grunts a name that is not yours. Nothing will hold you.","color":"gray"}
tellraw @s [{"translate":"rvn.call.answer","fallback":"[Answer]","color":"dark_aqua","bold":true,"clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 71"},"hoverEvent":{"action":"show_text","contents":{"translate":"rvn.call.npc_h","fallback":"Into the Overworld, near your last safe ground there. You will be bound to the Overworld."}}},"   ",{"translate":"rvn.call.refuse","fallback":"[Refuse]","color":"dark_gray","clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 72"}}]
