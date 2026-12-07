# rvn:vessel/count — compte les pièces d'armure en métal portées (tag d'objets #rvn:vessel).
# « execute if items » (1.20.5+) teste un emplacement précis sans lire de NBT.
scoreboard players operation @s rvn.vprev = @s rvn.vessel
scoreboard players set @s rvn.vessel 0
execute if items entity @s armor.head #rvn:vessel run scoreboard players add @s rvn.vessel 1
execute if items entity @s armor.chest #rvn:vessel run scoreboard players add @s rvn.vessel 1
execute if items entity @s armor.legs #rvn:vessel run scoreboard players add @s rvn.vessel 1
execute if items entity @s armor.feet #rvn:vessel run scoreboard players add @s rvn.vessel 1
# Passage à l'état d'Ombre, ou retour dans un corps : un son et un mot.
execute if score @s rvn.vessel matches 0 unless score @s rvn.vprev matches 0 run function rvn:vessel/to_shade
execute if score @s rvn.vprev matches 0 unless score @s rvn.vessel matches 0 run function rvn:vessel/to_body
execute if score @s rvn.vessel matches 4 unless entity @s[advancements={rvn:revenant/fortress=true}] run advancement grant @s only rvn:revenant/fortress
