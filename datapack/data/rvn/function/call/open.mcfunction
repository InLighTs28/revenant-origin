# rvn:call/open — à l'endroit du cercle : on pose la marque, on fait payer, on prévient le Revenant.
kill @e[type=minecraft:marker,tag=rvn.circle]
summon minecraft:marker ~ ~ ~ {Tags:["rvn.circle"]}
tag @a remove rvn.caller
tag @a remove rvn.forfeit
tag @a[tag=rvn.caller_new] add rvn.caller
tag @a remove rvn.caller_new
damage @p[tag=rvn.caller] 6 minecraft:magic
particle minecraft:soul_fire_flame ~ ~0.5 ~ 0.4 0.6 0.4 0.03 60
particle minecraft:sculk_soul ~ ~1 ~ 0.6 1 0.6 0.02 30
playsound minecraft:ambient.soul_sand_valley.mood block @a ~ ~ ~ 2 0.6
# vrai nom ? (#cn = numéro du nom, -1 = un nom faux)
scoreboard players set #ok rvn.tmp 0
execute as @a[scores={rvn.id=1..}] if score @s rvn.seal = #seal rvn.tmp run scoreboard players set #ok rvn.tmp 1
execute if score #ok rvn.tmp matches 1 as @a[scores={rvn.id=1..}] if score @s rvn.seal = #seal rvn.tmp run function rvn:call/ring {k:1}
execute if score #ok rvn.tmp matches 0 as @a[scores={rvn.id=1..}] run function rvn:call/ring {k:2}
execute unless entity @a[scores={rvn.call=1..}] run tellraw @a[tag=rvn.caller] {"translate":"rvn.call.silence","fallback":"The fire burns your name away. Only silence answers.","color":"dark_gray","italic":true}
execute unless entity @a[scores={rvn.call=1..}] run kill @e[type=minecraft:marker,tag=rvn.circle]
