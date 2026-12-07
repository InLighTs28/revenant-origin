# rvn:judgment/victory — la cible est morte dans le royaume (pouvoir rvn:souls, entrée « verdict »).
function rvn:souls/gain {n:10}
effect give @s minecraft:strength 90 0
effect give @s minecraft:resistance 90 0
title @s subtitle {"translate":"rvn.msg.verdict","fallback":"The verdict is final.","color":"dark_red"}
scoreboard players set @s rvn.jt 40
advancement grant @s only rvn:revenant/judgment
