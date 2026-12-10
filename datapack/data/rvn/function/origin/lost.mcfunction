# rvn:origin/lost — le joueur quitte l'origine. On nettoie ce qui pourrait rester actif.
# On garde rvn.id / rvn.bank / rvn.emp : s'il revient, son royaume l'attend.
tag @s remove rvn.at_altar
tag @s remove rvn.judging
function rvn:legion/dismiss
scoreboard players set @s rvn.jt 0
scoreboard players set @s rvn.tide 0
advancement revoke @s from rvn:revenant/root
attribute @s minecraft:generic.scale modifier remove rvn:revenant
tag @s remove rvn.is_rvn
attribute @s minecraft:generic.max_health modifier remove rvn:ascension
