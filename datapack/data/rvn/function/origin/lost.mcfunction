# rvn:origin/lost — le joueur quitte l'origine. On nettoie ce qui pourrait rester actif.
# On garde rvn.id / rvn.bank / rvn.emp : s'il revient, son royaume l'attend.
tag @s remove rvn.at_altar
tag @s remove rvn.judging
function rvn:legion/dismiss
scoreboard players set @s rvn.jt 0
scoreboard players set @s rvn.tide 0
advancement revoke @s from rvn:revenant/root
attribute @s minecraft:generic.scale modifier remove rvn:revenant
function rvn:fig/off_fade1
function rvn:fig/off_fade2
function rvn:fig/off_undone
function rvn:fig/off_reform
function rvn:fig/off_call
function rvn:fig/off_sun
function rvn:fig/off_meld
tag @s remove rvn.is_rvn
attribute @s minecraft:generic.max_health modifier remove rvn:ascension
execute if entity @s[tag=rvn.bound_c] run function rvn:pact/end
