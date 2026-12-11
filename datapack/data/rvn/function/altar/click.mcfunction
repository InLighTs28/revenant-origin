# rvn:altar/click — un bouton du menu a été cliqué (score rvn.menu = numéro du bouton).
# Sécurité : seulement si l'on vient d'ouvrir l'Autel et qu'on est toujours dans les Confins.
# (Les boutons de la Brèche, 61 à 64, marchent partout dans les Confins : rvn_spirit.py.)
execute if score @s rvn.menu matches 85..87 run return run function rvn:pact/terms
execute if score @s rvn.menu matches 81..82 run return run function rvn:pact/answer
execute if score @s rvn.menu matches 61..64 if dimension rvn:ashen_reach run return run function rvn:breach/click
execute if score @s rvn.menu matches 71..72 run return run function rvn:call/answer
execute unless entity @s[tag=rvn.at_altar] run tellraw @s {"translate":"rvn.msg.no_altar","fallback":"Only at your Altar, in the Ashen Reach.","color":"dark_gray"}
execute if entity @s[tag=rvn.at_altar] run function rvn:altar/do
scoreboard players set @s rvn.menu 0
