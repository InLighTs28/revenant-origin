# rvn:altar/deposit — les âmes portées passent dans la réserve sûre (rvn.bank).
# Clé « Souverain » (tag rvn.p_tithe) : +25 % au dépôt.
scoreboard players operation #q rvn.tmp = @s rvn.souls
scoreboard players set #4 rvn.tmp 4
scoreboard players operation #q rvn.tmp /= #4 rvn.tmp
execute if entity @s[tag=rvn.p_tithe] run scoreboard players operation @s rvn.souls += #q rvn.tmp
scoreboard players operation @s rvn.bank += @s rvn.souls
scoreboard players set @s rvn.souls 0
playsound minecraft:particle.soul_escape player @s ~ ~ ~ 1 0.6
particle minecraft:sculk_soul ~ ~1 ~ 0.5 0.5 0.5 0.05 30
function rvn:altar/menu
advancement grant @s only rvn:revenant/bank
