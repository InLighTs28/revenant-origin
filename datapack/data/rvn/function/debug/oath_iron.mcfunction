# rvn:debug/oath_iron — change de serment : vide l'arbre, puis pose toute la branche iron, clé comprise.
function rvn:debug/tree_clear
apoli:skill_tree buy @s rvn:oath_iron force
apoli:skill_tree buy @s rvn:grasp force
apoli:skill_tree buy @s rvn:tempered force
apoli:skill_tree buy @s rvn:judgment force
apoli:skill_tree buy @s rvn:forge force
apoli:skill_tree buy @s rvn:k_iron force
tellraw @s {"translate":"rvn.dbg.oath_ok","fallback":"Whole branch sworn: %s","color":"green","with":["iron"]}
