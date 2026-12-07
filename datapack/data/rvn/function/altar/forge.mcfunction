# rvn:altar/forge {slot} — Emprise 4 : imprègne la pièce portée (modificateur d'objet rvn:infuse_<slot>).
# La marque custom_data {rvn_infused:1b} empêche d'imprégner deux fois la même pièce.
$execute unless items entity @s armor.$(slot) #rvn:vessel run return run tellraw @s {"translate":"rvn.msg.no_piece","fallback":"Wear a metal piece in that slot.","color":"dark_gray"}
$execute if items entity @s armor.$(slot) *[minecraft:custom_data~{rvn_infused:1b}] run return run tellraw @s {"translate":"rvn.msg.infused","fallback":"This piece already holds souls.","color":"dark_gray"}
execute unless score @s rvn.bank matches 30.. run return run tellraw @s {"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}
scoreboard players remove @s rvn.bank 30
$item modify entity @s armor.$(slot) rvn:infuse_$(slot)
playsound minecraft:block.smithing_table.use player @s ~ ~ ~ 1 0.6
particle minecraft:soul_fire_flame ~ ~1 ~ 0.4 0.6 0.4 0.02 25
function rvn:altar/menu
