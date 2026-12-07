# rvn:legion/toggle — s'il y a des ombres à moi : on les renvoie. Sinon : on prépare l'appel.
scoreboard players operation #me rvn.tmp = @s rvn.id
scoreboard players set #n rvn.tmp 0
execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run scoreboard players add #n rvn.tmp 1
execute if score #n rvn.tmp matches 1.. run return run function rvn:legion/dismiss
execute if predicate rvn:daylight unless entity @s[tag=rvn.p_dusk] run return run title @s actionbar {"translate":"rvn.msg.sun","fallback":"The sun would scatter your shadows.","color":"gold"}
function rvn:legion/count
execute if score #oss rvn.tmp matches 0 run return run title @s actionbar {"translate":"rvn.msg.oss_empty","fallback":"Your Ossuary is empty. Raise shadows first.","color":"dark_gray"}
# La file d'attente : légendaires, puis colosses, traqueurs, soldats, jusqu'à #act ombres.
# Le pouvoir rvn:legion_spawner lit ces scores et fait apparaître les clones (une action Apoli ne
# peut pas être lancée depuis une fonction : on passe donc par des scores « file d'attente »).
scoreboard players set @s rvn.q4 0
scoreboard players set @s rvn.q5 0
scoreboard players set @s rvn.q6 0
scoreboard players set @s rvn.q7 0
scoreboard players set @s rvn.q1 0
scoreboard players set @s rvn.q2 0
scoreboard players set @s rvn.q3 0
function rvn:legion/plan
playsound minecraft:entity.warden.dig player @a ~ ~ ~ 0.6 1.4
