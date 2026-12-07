# rvn:veil/enter — mémorise où l'on était, puis part vers son domaine.
# Le point de retour est rangé dans le stockage rvn:ret sous la clé p<id> (une par Revenant).
execute store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
function rvn:veil/save with storage rvn:tmp id
function rvn:veil/to_domain
