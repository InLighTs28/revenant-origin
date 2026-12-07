# rvn:domain/build {w} — construit l'ouvrage w au centre du domaine du joueur.
# On se place au centre (x = id × 4096, y = 34, z = 0) ; l'ouvrage s'écrit en coordonnées relatives (~).
tag @s add rvn.building
execute store result storage rvn:tmp dom.x int 4096 run scoreboard players get @s rvn.id
$data modify storage rvn:tmp dom.w set value "$(w)"
function rvn:domain/build_m with storage rvn:tmp dom
tag @s remove rvn.building
