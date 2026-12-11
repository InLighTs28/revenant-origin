# rvn:pact/guard_sec — chaque seconde de « Garde-moi ».
tag @s add rvn.me
execute at @s if entity @a[tag=rvn.ctr,distance=..24] run effect give @a[tag=rvn.ctr] minecraft:resistance 2 0 true
execute at @s if entity @a[tag=rvn.ctr,distance=..24] run effect give @s minecraft:strength 2 0 true
execute at @s unless entity @a[tag=rvn.ctr,distance=..48] run scoreboard players remove @s rvn.anchor 20
execute at @s unless entity @a[tag=rvn.ctr,distance=..48] run title @s actionbar {"translate": "rvn.pact.gnaw", "fallback": "The Pact gnaws at you. Go back to your contractor.", "color": "dark_red"}
tag @s remove rvn.me
