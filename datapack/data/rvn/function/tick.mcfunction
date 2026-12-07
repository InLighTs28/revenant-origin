# rvn:tick — chaque tick, pour TOUT le monde (#minecraft:tick).
# Ici seulement ce qui ne dépend pas de l'origine : les cibles d'un Jugement en cours.
execute as @e[tag=rvn.judged] run function rvn:judgment/judged_tick
# Les échos (ombres des victimes) et les ombres de la Légion.
execute as @e[type=minecraft:marker,tag=rvn.echo] at @s run function rvn:echo/tick
execute as @e[tag=rvn.shadow,tag=!rvn.sunproof] at @s if predicate rvn:daylight run function rvn:legion/sunburn
# Les serments qui agissent sur les AUTRES joueurs (Veille) : voir rvn:oath/tick.
function rvn:oath/tick
