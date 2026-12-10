# rvn:bound/id — rvn:tmp an.id = mon numéro ; lien par défaut : l'Overworld.
execute store result storage rvn:tmp an.id int 1 run scoreboard players get @s rvn.id
function rvn:bound/default with storage rvn:tmp an
