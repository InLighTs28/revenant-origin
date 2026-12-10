# rvn:bound/reject — un portail l'a emporté : le monde le recrache à son dernier sol sûr.
execute store result storage rvn:tmp br.id int 1 run scoreboard players get @s rvn.id
execute if score @s rvn.dimc matches 0 run data modify storage rvn:tmp br.k set value "o"
execute if score @s rvn.dimc matches 1 run data modify storage rvn:tmp br.k set value "n"
execute if score @s rvn.dimc matches 2 run data modify storage rvn:tmp br.k set value "e"
execute if score @s rvn.dimc matches 4 run data modify storage rvn:tmp br.k set value "g"
function rvn:breach/go with storage rvn:tmp br
effect give @s minecraft:slowness 3 2 true
effect give @s minecraft:darkness 2 0 true
title @s actionbar {"translate":"rvn.msg.bound","fallback":"The portal will not take you. Only a call can carry you to another world.","color":"dark_aqua"}
playsound minecraft:block.respawn_anchor.deplete player @s ~ ~ ~ 1 0.6
