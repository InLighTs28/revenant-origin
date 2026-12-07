# rvn:veil/save {id} — copie la dimension et la position du joueur (NBT « Dimension » et « Pos »).
$data modify storage rvn:ret p$(id).dim set from entity @s Dimension
$data modify storage rvn:ret p$(id).x set from entity @s Pos[0]
$data modify storage rvn:ret p$(id).y set from entity @s Pos[1]
$data modify storage rvn:ret p$(id).z set from entity @s Pos[2]
