# rvn:altar/click — un bouton du menu a été cliqué (score rvn.menu = numéro du bouton).
# Sécurité : seulement si l'on vient d'ouvrir l'Autel et qu'on est toujours dans les Confins.
execute unless entity @s[tag=rvn.at_altar] run tellraw @s {"translate":"rvn.msg.no_altar","fallback":"Only at your Altar, in the Ashen Reach.","color":"dark_gray"}
execute if entity @s[tag=rvn.at_altar] run function rvn:altar/do
scoreboard players set @s rvn.menu 0
