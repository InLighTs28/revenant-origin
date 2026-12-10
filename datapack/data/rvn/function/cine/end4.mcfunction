scoreboard players set @s rvn.cinek 0
function rvn:cine/unfreeze
execute if entity @s[tag=rvn.awakening] run function rvn:awaken/done
