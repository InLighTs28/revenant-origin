# rvn:debug/oath_veil — change de serment : vide l'arbre, puis pose toute la branche veil, clé comprise.
function rvn:debug/tree_clear
apoli:skill_tree buy @s rvn:oath_veil force
apoli:skill_tree buy @s rvn:throne force
apoli:skill_tree buy @s rvn:night force
apoli:skill_tree buy @s rvn:deep force
apoli:skill_tree buy @s rvn:mist force
apoli:skill_tree buy @s rvn:k_realm force
tellraw @s {"translate":"rvn.dbg.oath_ok","fallback":"Whole branch sworn: %s","color":"green","with":["veil"]}
