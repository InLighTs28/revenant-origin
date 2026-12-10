# rvn:debug/oath_shadow — change de serment : vide l'arbre, puis pose toute la branche shadow, clé comprise.
function rvn:debug/tree_clear
apoli:skill_tree buy @s rvn:oath_shadow force
apoli:skill_tree buy @s rvn:legion force
apoli:skill_tree buy @s rvn:call force
apoli:skill_tree buy @s rvn:dusk force
apoli:skill_tree buy @s rvn:ossuary force
apoli:skill_tree buy @s rvn:k_shadow force
tellraw @s {"translate":"rvn.dbg.oath_ok","fallback":"Whole branch sworn: %s","color":"green","with":["shadow"]}
