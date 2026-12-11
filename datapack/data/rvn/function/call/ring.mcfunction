# rvn:call/ring {k} — en tant que le Revenant : quelqu'un l'appelle (1 = son vrai nom, 2 = un nom faux).
execute if score @s rvn.forsw matches 1.. run return run scoreboard players set @s rvn.call 0
$scoreboard players set @s rvn.call $(k)
scoreboard players set @s rvn.callt 1200
playsound minecraft:block.bell.resonate player @s ~ ~ ~ 1 0.5
tellraw @s ["\n",{"translate":"rvn.call.head","fallback":"A CALL THROUGH THE VEIL","color":"#6FECDE","bold":true}]
execute if score @s rvn.call matches 1 run tellraw @s [{"translate":"rvn.call.true","fallback":"%s burns the Mark of your true name. If you answer, you will name your terms, and be bound to serve.","color":"gray","with":[{"selector":"@p[tag=rvn.caller]","color":"white"}]}]
execute if score @s rvn.call matches 2 run tellraw @s [{"translate":"rvn.call.false","fallback":"%s calls you with a Mark that is not yours. Nothing will hold you.","color":"gray","with":[{"selector":"@p[tag=rvn.caller]","color":"white"}]}]
tellraw @s [{"translate":"rvn.call.answer","fallback":"[Answer]","color":"dark_aqua","bold":true,"clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 71"},"hoverEvent":{"action":"show_text","contents":{"translate":"rvn.call.answer_h","fallback":"Cross the veil to the circle, from anywhere, even while reforming."}}},"   ",{"translate":"rvn.call.refuse","fallback":"[Refuse]","color":"dark_gray","clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 72"}}]
