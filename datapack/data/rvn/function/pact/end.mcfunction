# rvn:pact/end — fin du Pacte, quelle qu'en soit la raison.
execute as @a[tag=rvn.ctr_blood] run attribute @s minecraft:generic.max_health modifier remove rvn:pact
tag @a remove rvn.ctr_blood
clear @a[tag=rvn.ctr] minecraft:paper[minecraft:custom_data={rvn_contract:1}]
scoreboard players set @a[tag=rvn.bound_c] rvn.pact 0
scoreboard players set @a[tag=rvn.bound_c] rvn.pguard 0
scoreboard players set @a[tag=rvn.bound_c] rvn.preap 0
scoreboard players set @a[tag=rvn.bound_c] rvn.pcome 0
scoreboard players set #pcome rvn.tmp 0
tag @a remove rvn.ctr
tag @a remove rvn.bound_c
tag @a remove rvn.ctr_soul
