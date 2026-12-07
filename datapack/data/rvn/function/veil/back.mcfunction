# rvn:veil/back — retour au point mémorisé (ou au spawn du monde si rien n'est mémorisé).
execute store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
function rvn:veil/back_m with storage rvn:tmp id
