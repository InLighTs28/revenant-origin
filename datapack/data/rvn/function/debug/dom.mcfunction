# rvn:debug/dom {n} — fixe l'Emprise (0 à 5) sans passer par l'Autel. Les points de Voie ne sont pas donnés.
$scoreboard players set @s rvn.emp $(n)
tellraw @s [{"text":"Dominion → ","color":"gray"},{"score":{"name":"@s","objective":"rvn.emp"},"color":"gold"}]
