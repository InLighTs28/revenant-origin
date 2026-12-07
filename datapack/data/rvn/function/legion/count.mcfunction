# rvn:legion/count — #oss = ombres dans l'Ossuaire, #cap = places (3 + Emprise, +4 avec « Ossuaire profond »).
scoreboard players operation #oss rvn.tmp = @s rvn.o1
scoreboard players operation #oss rvn.tmp += @s rvn.o2
scoreboard players operation #oss rvn.tmp += @s rvn.o3
execute if entity @s[tag=rvn.l4] run scoreboard players add #oss rvn.tmp 1
execute if entity @s[tag=rvn.l5] run scoreboard players add #oss rvn.tmp 1
execute if entity @s[tag=rvn.l6] run scoreboard players add #oss rvn.tmp 1
execute if entity @s[tag=rvn.l7] run scoreboard players add #oss rvn.tmp 1
scoreboard players operation #cap rvn.tmp = @s rvn.emp
scoreboard players add #cap rvn.tmp 3
execute if entity @s[tag=rvn.p_ossuary] run scoreboard players add #cap rvn.tmp 4
# #act = ombres actives en même temps : 1, +1 aux paliers 2 et 4, +1 « Légion élargie », +1 « Monarque » (max 4).
scoreboard players set #act rvn.tmp 1
execute if score @s rvn.emp matches 2.. run scoreboard players add #act rvn.tmp 1
execute if score @s rvn.emp matches 4.. run scoreboard players add #act rvn.tmp 1
execute if entity @s[tag=rvn.p_legion] run scoreboard players add #act rvn.tmp 1
execute if entity @s[tag=rvn.p_monarch] run scoreboard players add #act rvn.tmp 1
# Serments : le Nécromant +1, le Tyran n'en garde qu'une.
execute if entity @s[tag=rvn.c_shadow] run scoreboard players add #act rvn.tmp 1
execute if score #act rvn.tmp matches 6.. run scoreboard players set #act rvn.tmp 5
execute if entity @s[tag=rvn.c_iron] run scoreboard players set #act rvn.tmp 1
