# rvn:breach/snap {id} — retient le dernier sol sûr : g<id> (n'importe où), o/n/e<id> (par dimension).
$data modify storage rvn:ret g$(id).dim set from entity @s Dimension
$data modify storage rvn:ret g$(id).x set from entity @s Pos[0]
$data modify storage rvn:ret g$(id).y set from entity @s Pos[1]
$data modify storage rvn:ret g$(id).z set from entity @s Pos[2]
$execute if dimension minecraft:overworld run data modify storage rvn:ret o$(id) set from storage rvn:ret g$(id)
$execute if dimension minecraft:the_nether run data modify storage rvn:ret n$(id) set from storage rvn:ret g$(id)
$execute if dimension minecraft:the_end run data modify storage rvn:ret e$(id) set from storage rvn:ret g$(id)
