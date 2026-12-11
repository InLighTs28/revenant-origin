execute as @a[tag=rvn.bound_c] run scoreboard players set @s rvn.preap 3600
tellraw @s {"translate": "rvn.pact.reap_s", "fallback": "Every soul it takes for three minutes is partly yours.", "color": "#9FE8DE", "italic": true}
title @a[tag=rvn.bound_c] actionbar {"translate": "rvn.pact.reap_r", "fallback": "ORDER: reap for your contractor (3 min).", "color": "#6FECDE"}
