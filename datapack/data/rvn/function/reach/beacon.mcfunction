# rvn:reach/beacon — toutes les secondes : une colonne d'âmes monte au-dessus de mon Autel (visible de loin).
execute store result storage rvn:tmp bc.x int 4096 run scoreboard players get @s rvn.id
function rvn:reach/beacon_m with storage rvn:tmp bc
