# rvn:debug/oath_vigil — change de serment : vide l'arbre, puis pose toute la branche vigil, clé comprise.
function rvn:debug/tree_clear
apoli:skill_tree buy @s rvn:oath_vigil force
apoli:skill_tree buy @s rvn:pact force
apoli:skill_tree buy @s rvn:reprieve force
apoli:skill_tree buy @s rvn:lantern force
apoli:skill_tree buy @s rvn:guard force
apoli:skill_tree buy @s rvn:k_vigil force
tellraw @s {"translate":"rvn.dbg.oath_ok","fallback":"Whole branch sworn: %s","color":"green","with":["vigil"]}
