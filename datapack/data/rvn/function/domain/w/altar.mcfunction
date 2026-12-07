# Ouvrage : l'Autel. Une dalle 9×9 de pierre noire polie, l'autel (deepslate renforcée) au centre.
fill ~-4 ~ ~-4 ~4 ~ ~4 minecraft:polished_blackstone
fill ~-3 ~ ~-3 ~3 ~ ~3 minecraft:polished_blackstone_bricks
setblock ~ ~1 ~ minecraft:reinforced_deepslate
setblock ~-4 ~1 ~-4 minecraft:soul_lantern
setblock ~4 ~1 ~-4 minecraft:soul_lantern
setblock ~-4 ~1 ~4 minecraft:soul_lantern
setblock ~4 ~1 ~4 minecraft:soul_lantern
tag @a[tag=rvn.building] add rvn.altar_built
particle minecraft:sculk_soul ~ ~2 ~ 2 1 2 0.02 80 force
