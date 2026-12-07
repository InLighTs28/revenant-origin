# rvn:legion/arise_fail — l'ombre résiste. Au 3e échec, l'écho se disperse.
scoreboard players remove @e[tag=rvn.esel] rvn.etry 1
execute at @e[tag=rvn.esel] run particle minecraft:smoke ~ ~ ~ 0.2 0.4 0.2 0.02 12
playsound minecraft:particle.soul_escape player @a ~ ~ ~ 1 0.4
execute if score @e[tag=rvn.esel,limit=1] rvn.etry matches ..0 run title @s actionbar {"translate":"rvn.msg.echo_gone","fallback":"The shadow tears itself apart.","color":"dark_gray"}
execute unless score @e[tag=rvn.esel,limit=1] rvn.etry matches ..0 run title @s actionbar {"translate":"rvn.msg.resist","fallback":"The shadow resists...","color":"gray"}
execute if score @e[tag=rvn.esel,limit=1] rvn.etry matches ..0 run kill @e[tag=rvn.esel]
tag @e[tag=rvn.esel] remove rvn.esel
