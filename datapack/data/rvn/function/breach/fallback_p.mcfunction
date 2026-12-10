# jamais rien mémorisé : le dernier sol sûr, sinon l'Overworld
execute store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
function rvn:breach/fallback_p_m with storage rvn:tmp id
