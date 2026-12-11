kill @e[type=minecraft:marker,tag=rvn.wisp,distance=..1.8,limit=1,sort=nearest]
function rvn:souls/gain {n:2}
playsound minecraft:entity.allay.item_taken player @s ~ ~ ~ 0.8 0.6
particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.5 0.3 0.03 8
