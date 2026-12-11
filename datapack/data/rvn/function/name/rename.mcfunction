# rvn:name/rename — Autel, 60 âmes déposées : un nouveau sceau. Les Empreintes en circulation mentent.
execute if score @s rvn.bank matches ..59 run return run tellraw @s {"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}
scoreboard players remove @s rvn.bank 60
function rvn:name/new_seal
tellraw @s {"translate":"rvn.name.renamed","fallback":"You burn your old name. Every Mark that carried it now lies.","color":"#C0504D","italic":true}
playsound minecraft:entity.wither.ambient player @s ~ ~ ~ 0.6 0.5
