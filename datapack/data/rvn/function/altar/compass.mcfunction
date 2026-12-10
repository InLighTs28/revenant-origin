# rvn:altar/compass — une boussole qui pointe vers mon Autel, dans les Confins.
execute store result storage rvn:tmp bc.x int 4096 run scoreboard players get @s rvn.id
function rvn:altar/compass_m with storage rvn:tmp bc
