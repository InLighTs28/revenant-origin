# rvn:oath/pact — en tant que le Gardien : chaque créature tuée par un allié à 16 blocs = +1 âme.
scoreboard players set #pk rvn.tmp 0
execute as @a[distance=0.1..16,scores={rvn.mk=1..}] run scoreboard players operation #pk rvn.tmp += @s rvn.mk
execute if score #pk rvn.tmp matches 0 run return 0
scoreboard players operation @s rvn.souls += #pk rvn.tmp
function rvn:souls/clamp
particle minecraft:sculk_soul ~ ~1.5 ~ 0.2 0.2 0.2 0.02 4
