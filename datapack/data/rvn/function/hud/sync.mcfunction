# rvn:hud/sync — copie les scores dans les ressources Apoli (les jauges visibles).
# Les scores restent la vérité ; les ressources ne servent qu'à l'affichage.
scoreboard players operation #a rvn.tmp = @s rvn.anchor
scoreboard players operation #a rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:anchor = #a rvn.tmp
apoli:resource operation @s rvn:souls_bar = @s rvn.souls
apoli:resource operation @s rvn:dark_tide_bar = @s rvn.tide
