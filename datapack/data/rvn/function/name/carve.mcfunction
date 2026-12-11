# rvn:name/carve — Autel, 10 âmes déposées : une Empreinte, dans tes mains.
execute if score @s rvn.bank matches ..9 run return run tellraw @s {"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}
scoreboard players remove @s rvn.bank 10
function rvn:name/drop_here
tellraw @s {"translate":"rvn.name.carved","fallback":"You press your name into the paper. Give it to whom you choose.","color":"#9FE8DE","italic":true}
playsound minecraft:block.sculk_catalyst.bloom player @s ~ ~ ~ 1 0.6
