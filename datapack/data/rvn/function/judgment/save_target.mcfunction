# rvn:judgment/save_target {id}
$data modify storage rvn:ret j$(id).dim set from entity @s Dimension
$execute as @e[tag=rvn.jtarget,limit=1] run data modify storage rvn:ret j$(id).x set from entity @s Pos[0]
$execute as @e[tag=rvn.jtarget,limit=1] run data modify storage rvn:ret j$(id).y set from entity @s Pos[1]
$execute as @e[tag=rvn.jtarget,limit=1] run data modify storage rvn:ret j$(id).z set from entity @s Pos[2]
