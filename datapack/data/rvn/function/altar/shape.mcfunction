# rvn:altar/shape {w, cost} — façonne un ouvrage du royaume (une seule fois chacun : tag rvn.b_<w>).
$execute if entity @s[tag=rvn.b_$(w)] run return run tellraw @s {"translate":"rvn.msg.built","fallback":"Already raised.","color":"dark_gray"}
$execute unless score @s rvn.bank matches $(cost).. run return run tellraw @s {"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}
$scoreboard players remove @s rvn.bank $(cost)
$tag @s add rvn.b_$(w)
$function rvn:domain/build {w:"$(w)"}
playsound minecraft:block.sculk_shrieker.shriek player @s ~ ~ ~ 0.6 0.5
function rvn:altar/menu
