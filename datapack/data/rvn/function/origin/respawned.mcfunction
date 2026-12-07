# rvn:origin/respawned — le Revenant réapparaît après sa mort.
# Une âme qui meurt laisse échapper la moitié de ce qu'elle porte.
scoreboard players operation @s rvn.souls /= #2 rvn.tmp
scoreboard players set @s rvn.anchor 2000
scoreboard players set @s rvn.tide 0
scoreboard players set @s rvn.shell 0
# Mort pendant un Jugement : le duel s'arrête (la cible rentrera seule, voir judged_tick).
scoreboard players set @s rvn.jt 0
tag @s remove rvn.judging
effect give @s minecraft:saturation 1 20 true
tellraw @s [{"translate":"rvn.msg.death","fallback":"Half of the souls you carried slip away. %s remain.","color":"dark_gray","with":[{"score":{"name":"@s","objective":"rvn.souls"},"color":"dark_aqua"}]}]
