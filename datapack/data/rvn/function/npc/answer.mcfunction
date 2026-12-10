# rvn:npc/answer — répondre à un petit appel : l'Overworld, face à l'invocateur, dont la vie est due.
scoreboard players set @s rvn.reform 0
tag @s remove rvn.at_altar
execute store result storage rvn:tmp br.id int 1 run scoreboard players get @s rvn.id
data modify storage rvn:tmp br.k set value "o"
function rvn:breach/go with storage rvn:tmp br
function rvn:bound/set_o
tag @s add rvn.vtp
execute at @s if score @s rvn.npck matches 1 run summon minecraft:witch ^ ^ ^4 {Tags:["rvn.npc_owed"],Glowing:1b,PersistenceRequired:1b}
execute at @s if score @s rvn.npck matches 2 run summon minecraft:piglin ^ ^ ^4 {Tags:["rvn.npc_owed"],Glowing:1b,PersistenceRequired:1b}
execute at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.6 1 0.6 0.05 60
execute at @s run playsound minecraft:entity.warden.emerge player @a ~ ~ ~ 1.5 0.8
title @s actionbar {"translate":"rvn.call.npc_free","fallback":"Unbound. Their life is yours for one minute.","color":"dark_red"}
scoreboard players set @s rvn.npcf 1200
scoreboard players set @s rvn.call 0
scoreboard players set @s rvn.callt 0
advancement grant @s only rvn:revenant/called
scoreboard players set @s rvn.cinek 3
scoreboard players set @s rvn.cine 0
