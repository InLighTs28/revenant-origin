# rvn:legion/bind {c} — en tant que le CLONE qui vient d'apparaître.
# On le marque, on retient son maître et sa classe, et on recopie les nœuds de la Voie des Ombres.
tag @s add rvn.shadow
$tag @s add rvn.sc$(c)
$scoreboard players set @s rvn.ecls $(c)
scoreboard players operation @s rvn.eown = @p[tag=rvn.owner] rvn.id
execute if entity @p[tag=rvn.owner,tag=rvn.p_knights] run tag @s add rvn.knight
execute if entity @p[tag=rvn.owner,tag=rvn.p_dusk] run tag @s add rvn.sunproof
execute if entity @p[tag=rvn.owner,tag=rvn.p_monarch] run tag @s add rvn.monarch
execute if entity @p[tag=rvn.owner,tag=rvn.p_guard] run tag @s add rvn.guard
particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.6 0.3 0.03 20
# L'Ascension du maître (rvn_ascend.py) : +2 PV et +0,25 dégâts par palier.
execute if score @p[tag=rvn.owner] rvn.asct matches 1.. store result storage rvn:asc hp int 2 run scoreboard players get @p[tag=rvn.owner] rvn.asct
execute if score @p[tag=rvn.owner] rvn.asct matches 1.. store result storage rvn:asc dmg double 0.25 run scoreboard players get @p[tag=rvn.owner] rvn.asct
execute if score @p[tag=rvn.owner] rvn.asct matches 1.. run function rvn:ascend/shadow with storage rvn:asc
