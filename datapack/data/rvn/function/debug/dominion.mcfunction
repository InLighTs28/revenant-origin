# Emprise +1 sans payer : mêmes effets qu'à l'Autel (points de Voie, Seuil, avancements).
execute if score @s rvn.emp matches 5.. run return run tellraw @s {"translate":"rvn.dbg.max","fallback":"Dominion is already 5.","color":"red"}
scoreboard players add @s rvn.bank 2000
function rvn:altar/raise
