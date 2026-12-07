# rvn:reach/tick — chaque tick, quand le Revenant est dans les Confins.
scoreboard players add @s rvn.rtick 1
# On attend 10 ticks que les chunks autour du joueur soient chargés avant de construire.
execute if score @s rvn.rtick matches 10 unless entity @s[tag=rvn.altar_built] run function rvn:domain/build {w:"altar"}
execute if entity @s[predicate=rvn:sneaking] if block ~ ~-1 ~ minecraft:gilded_blackstone run function rvn:domain/throne_sit
execute unless entity @s[predicate=rvn:sneaking] run scoreboard players set @s rvn.throne 0
