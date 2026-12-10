# rvn:debug/oath_shroud — change de serment : vide l'arbre, puis pose toute la branche shroud, clé comprise.
function rvn:debug/tree_clear
apoli:skill_tree buy @s rvn:oath_shroud force
apoli:skill_tree buy @s rvn:unseen force
apoli:skill_tree buy @s rvn:mark force
apoli:skill_tree buy @s rvn:phantom force
apoli:skill_tree buy @s rvn:sever force
apoli:skill_tree buy @s rvn:k_shroud force
tellraw @s {"translate":"rvn.dbg.oath_ok","fallback":"Whole branch sworn: %s","color":"green","with":["shroud"]}
