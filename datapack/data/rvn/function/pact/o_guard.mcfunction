execute as @a[tag=rvn.bound_c] run scoreboard players set @s rvn.pguard 3600
tellraw @s {"translate": "rvn.pact.guard_s", "fallback": "It must stay at your side for three minutes.", "color": "#9FE8DE", "italic": true}
title @a[tag=rvn.bound_c] actionbar {"translate": "rvn.pact.guard_r", "fallback": "ORDER: guard your contractor (3 min). Stay close.", "color": "#6FECDE"}
