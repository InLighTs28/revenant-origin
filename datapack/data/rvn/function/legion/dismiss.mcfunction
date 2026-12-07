# rvn:legion/dismiss — renvoie toutes mes ombres dans l'Ossuaire (elles ne sont pas perdues).
scoreboard players operation #me rvn.tmp = @s rvn.id
execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.6 0.3 0.03 15
execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run kill @s
scoreboard players set @s rvn.q4 0
scoreboard players set @s rvn.q5 0
scoreboard players set @s rvn.q6 0
scoreboard players set @s rvn.q7 0
scoreboard players set @s rvn.q1 0
scoreboard players set @s rvn.q2 0
scoreboard players set @s rvn.q3 0
title @s actionbar {"translate":"rvn.msg.dismiss","fallback":"Your shadows sink back into the Ossuary.","color":"dark_purple"}
