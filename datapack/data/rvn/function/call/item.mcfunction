# rvn:call/item — en tant qu'un objet posé dans un feu de camp des âmes. Quel nom porte-t-il ?
execute if data entity @s Item.components."minecraft:custom_data".rvn_contract run return 0
execute if data entity @s Item.components."minecraft:custom_data".rvn_scroll run return 0
scoreboard players set #cn rvn.tmp -2
execute if data entity @s Item.components."minecraft:custom_name" run scoreboard players set #cn rvn.tmp -1
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Vael-Kor"'}}}] run scoreboard players set #cn rvn.tmp 0
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Ommrath"'}}}] run scoreboard players set #cn rvn.tmp 1
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Sadruun"'}}}] run scoreboard players set #cn rvn.tmp 2
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Kethis-Vahl"'}}}] run scoreboard players set #cn rvn.tmp 3
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Morvane"'}}}] run scoreboard players set #cn rvn.tmp 4
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Ulgrath"'}}}] run scoreboard players set #cn rvn.tmp 5
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Tzerak"'}}}] run scoreboard players set #cn rvn.tmp 6
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Nhal-Dur"'}}}] run scoreboard players set #cn rvn.tmp 7
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Vorrask"'}}}] run scoreboard players set #cn rvn.tmp 8
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Ishkaal"'}}}] run scoreboard players set #cn rvn.tmp 9
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Drevun"'}}}] run scoreboard players set #cn rvn.tmp 10
execute if entity @s[nbt={Item:{components:{"minecraft:custom_name":'"Zahrim"'}}}] run scoreboard players set #cn rvn.tmp 11
# pas de nom du tout : ce n'est qu'un papier qui brûle
execute if score #cn rvn.tmp matches -2 run return 0
# l'invocateur : le vivant le plus proche (pas un Revenant)
tag @a remove rvn.caller_new
tag @p[distance=..8,tag=!rvn.is_rvn] add rvn.caller_new
execute unless entity @a[tag=rvn.caller_new] run return 0
execute unless entity @p[tag=rvn.caller_new,advancements={rvn:calling/s1=true,rvn:calling/s2=true,rvn:calling/s3=true}] run tellraw @p[tag=rvn.caller_new] {"translate":"rvn.call.unread","fallback":"The blue fire does not know you. (Gather the first three Scrolls of the Calling.)","color":"dark_gray","italic":true}
execute unless entity @p[tag=rvn.caller_new,advancements={rvn:calling/s1=true,rvn:calling/s2=true,rvn:calling/s3=true}] run return run tag @a remove rvn.caller_new
function rvn:call/open
kill @s
