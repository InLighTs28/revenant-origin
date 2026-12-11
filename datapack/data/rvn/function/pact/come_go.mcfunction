# rvn:pact/come_go — en tant que le Revenant : arraché jusqu'au contractant.
execute unless entity @a[tag=rvn.ctr] run return 0
execute unless dimension rvn:ashen_reach store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
execute unless dimension rvn:ashen_reach run function rvn:veil/save with storage rvn:tmp id
scoreboard players set @s rvn.reform 0
tag @s remove rvn.at_altar
tp @s @p[tag=rvn.ctr]
execute at @s run function rvn:bound/here
scoreboard players set @s rvn.cinek 3
scoreboard players set @s rvn.cine 0
execute at @s run playsound minecraft:entity.warden.emerge player @a ~ ~ ~ 1 1.1
