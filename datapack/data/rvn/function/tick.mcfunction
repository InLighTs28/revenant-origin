# rvn:tick — chaque tick, pour TOUT le monde (#minecraft:tick).
# Ici seulement ce qui ne dépend pas de l'origine : les cibles d'un Jugement en cours.
execute as @e[tag=rvn.judged] run function rvn:judgment/judged_tick
# Les échos (ombres des victimes) et les ombres de la Légion.
execute as @e[type=minecraft:marker,tag=rvn.echo] at @s run function rvn:echo/tick
execute as @e[tag=rvn.shadow,tag=!rvn.sunproof] at @s if predicate rvn:daylight run function rvn:legion/sunburn
# Les serments qui agissent sur les AUTRES joueurs (Veille) : voir rvn:oath/tick.
function rvn:oath/tick
# Le Pacte : l'invocateur qui fixe le prix, le contractant, et les clics sur les ordres.
execute as @a[tag=rvn.ctr_wait] run function rvn:pact/wait_tick
execute as @a[scores={rvn.order=1..}] run function rvn:pact/order
execute as @a[tag=rvn.ctr,scores={rvn.cdeath=1..}] run function rvn:pact/ctr_died
execute as @a[tag=rvn.ctr] run function rvn:pact/ctr_tick
execute if score #pcome rvn.tmp matches 1.. run scoreboard players remove #pcome rvn.tmp 1
