# rvn:judgment/cast — le rayon a tagué la cible (rvn.jtarget). On ouvre le duel.
# La vraie recharge (150 s) est un score (rvn.jcd) : si l'on rate, on ne la paie pas.
execute if score @s rvn.jcd matches 1.. run tag @e[tag=rvn.jtarget] remove rvn.jtarget
execute if score @s rvn.jcd matches 1.. run return run title @s actionbar {"translate":"rvn.msg.judg_cd","fallback":"Judgment is not ready.","color":"dark_gray"}
execute unless entity @e[tag=rvn.jtarget] run return run title @s actionbar {"translate":"rvn.msg.judg_miss","fallback":"No soul to judge in your sight.","color":"dark_gray"}
execute if dimension rvn:ashen_reach run tag @e[tag=rvn.jtarget] remove rvn.jtarget
execute if dimension rvn:ashen_reach run return run title @s actionbar {"translate":"rvn.msg.judg_here","fallback":"You already stand in your realm.","color":"dark_gray"}
scoreboard players set @s rvn.jcd 3000
scoreboard players set @s rvn.jt 200
tag @s add rvn.judging
# Points de retour : le lanceur sous p<id>, la cible sous j<id> (même dimension que le lanceur).
execute store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
function rvn:veil/save with storage rvn:tmp id
function rvn:judgment/save_target with storage rvn:tmp id
# La cible retient qui la juge et combien de temps.
scoreboard players operation #id rvn.tmp = @s rvn.id
execute as @e[tag=rvn.jtarget] run scoreboard players operation @s rvn.jsrc = #id rvn.tmp
scoreboard players set @e[tag=rvn.jtarget] rvn.jt 200
tag @e[tag=rvn.jtarget] add rvn.judged
# Départ : la cible au sud du Cercle, le lanceur au nord, face à face.
execute store result storage rvn:tmp dom.x int 4096 run scoreboard players get @s rvn.id
function rvn:judgment/tp_both with storage rvn:tmp dom
tag @e[tag=rvn.jtarget] remove rvn.jtarget
title @s title {"translate":"rvn.msg.judg","fallback":"Judgment","color":"dark_red"}
playsound minecraft:entity.wither.spawn player @a ~ ~ ~ 0.6 1.6
