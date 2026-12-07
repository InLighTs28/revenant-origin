# rvn:judgment/release — la cible rentre chez elle (clé j<id du lanceur>).
tag @s remove rvn.judged
execute store result storage rvn:tmp jid.id int 1 run scoreboard players get @s rvn.jsrc
function rvn:judgment/release_m with storage rvn:tmp jid
