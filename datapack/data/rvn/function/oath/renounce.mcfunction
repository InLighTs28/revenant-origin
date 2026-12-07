# rvn:oath/renounce — bouton de l'Autel. Coûte 100 âmes déposées ; rvn:oath_queue fait le reste.
execute unless score @s rvn.bank matches 100.. run return run tellraw @s {"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"red"}
scoreboard players remove @s rvn.bank 100
# Les ombres d'un serment rompu retournent à l'Ossuaire.
function rvn:legion/dismiss
scoreboard players set @s rvn.respec 1
playsound minecraft:block.chain.break player @s ~ ~ ~ 1 0.5
particle minecraft:large_smoke ~ ~1 ~ 0.5 0.8 0.5 0.02 30
