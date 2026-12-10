# rvn:debug/lobby — reconstruit la clairière et le parvis de MON domaine (mondes déjà commencés).
tag @s add rvn.building
execute store result storage rvn:tmp dom.x int 4096 run scoreboard players get @s rvn.id
data modify storage rvn:tmp dom.w set value "altar"
function rvn:domain/build_m with storage rvn:tmp dom
tag @s remove rvn.building
