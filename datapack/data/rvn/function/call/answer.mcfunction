# rvn:call/answer — en tant que le Revenant ; rvn.menu = 71 (répondre) ou 72 (refuser).
execute if score @s rvn.menu matches 72 run function rvn:call/close
execute if score @s rvn.menu matches 72 run return run scoreboard players set @s rvn.menu 0
scoreboard players set @s rvn.menu 0
execute unless score @s rvn.call matches 1.. run return run tellraw @s {"translate":"rvn.call.gone","fallback":"The call has faded.","color":"dark_gray"}
execute if score @s rvn.call matches 3 run return run function rvn:npc/answer
execute unless entity @e[type=minecraft:marker,tag=rvn.circle] run return run function rvn:call/close
# on garde « là où j'étais » si l'on part du monde
execute unless dimension rvn:ashen_reach store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
execute unless dimension rvn:ashen_reach run function rvn:veil/save with storage rvn:tmp id
scoreboard players set @s rvn.reform 0
tag @s remove rvn.at_altar
execute at @e[type=minecraft:marker,tag=rvn.circle,limit=1] run tp @s ~ ~0.5 ~
execute at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.6 1 0.6 0.05 60
execute at @s run playsound minecraft:entity.warden.emerge player @a ~ ~ ~ 1.5 0.8
effect give @s minecraft:slow_falling 3 0 true
execute if score @s rvn.call matches 1 run function rvn:call/pact
execute if score @s rvn.call matches 2 run function rvn:call/betray
advancement grant @s only rvn:revenant/called
scoreboard players set @s rvn.call 0
scoreboard players set @s rvn.callt 0
kill @e[type=minecraft:marker,tag=rvn.circle]
execute at @s run function rvn:bound/here
scoreboard players set @s rvn.cinek 3
scoreboard players set @s rvn.cine 0
