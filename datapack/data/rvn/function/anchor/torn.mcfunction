# rvn:anchor/torn — l'Ombre s'est effacée : elle est arrachée au monde.
scoreboard players set @s rvn.anchor 600
effect give @s minecraft:weakness 30 0
effect give @s minecraft:darkness 3 0 true
title @s title {"translate":"rvn.msg.torn","fallback":"Torn from the world","color":"dark_aqua"}
function rvn:veil/enter
