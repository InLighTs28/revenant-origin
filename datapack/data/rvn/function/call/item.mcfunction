# rvn:call/item — en tant qu'un objet posé dans un feu de camp des âmes. Porte-t-il un nom ?
execute if data entity @s Item.components."minecraft:custom_data".rvn_contract run return 0
execute if data entity @s Item.components."minecraft:custom_data".rvn_scroll run return 0
# #cn : -2 = rien, -1 = un faux nom (papier renommé, ou Empreinte d'un autre sceau), 1 = une Empreinte
scoreboard players set #cn rvn.tmp -2
execute if data entity @s Item.components."minecraft:custom_name" run scoreboard players set #cn rvn.tmp -1
execute if data entity @s Item.components."minecraft:custom_data".rvn_name run scoreboard players set #cn rvn.tmp 1
execute if score #cn rvn.tmp matches -2 run return 0
scoreboard players set #seal rvn.tmp 0
execute if score #cn rvn.tmp matches 1 store result score #seal rvn.tmp run data get entity @s Item.components."minecraft:custom_data".rvn_name
tag @a remove rvn.caller_new
tag @p[distance=..8,tag=!rvn.is_rvn] add rvn.caller_new
execute unless entity @a[tag=rvn.caller_new] run return 0
execute unless entity @p[tag=rvn.caller_new,advancements={rvn:calling/s1=true,rvn:calling/s2=true,rvn:calling/s3=true}] run tellraw @p[tag=rvn.caller_new] {"translate":"rvn.call.unread","fallback":"The blue fire does not know you. (Gather the first three Scrolls of the Calling.)","color":"dark_gray","italic":true}
execute unless entity @p[tag=rvn.caller_new,advancements={rvn:calling/s1=true,rvn:calling/s2=true,rvn:calling/s3=true}] run return run tag @a remove rvn.caller_new
function rvn:call/open
kill @s
