# rvn:npc/timer — lié au Nether, sans appel en cours et reformé : un petit appel toutes les 3 à 6 minutes.
execute if score @s rvn.npct matches 1.. run return run scoreboard players remove @s rvn.npct 1
execute store result score @s rvn.npct run random value 3600..7200
execute if score @s rvn.call matches 1.. run return 0
execute if score @s rvn.reform matches 1.. run return 0
function rvn:npc/ring
