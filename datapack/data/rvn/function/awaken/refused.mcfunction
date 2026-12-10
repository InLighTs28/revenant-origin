# rvn:awaken/refused — un autre porte déjà ce nom dans ce monde : la mort reprend son dû.
tag @s remove rvn.awakening
scoreboard players set @s rvn.cinek 0
function rvn:cine/unfreeze
tellraw @s {"translate":"rvn.msg.refused","fallback":"Something else already walks the Ashen Reach. Death takes you after all.","color":"dark_gray","italic":true}
kill @s
