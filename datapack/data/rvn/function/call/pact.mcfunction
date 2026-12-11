# rvn:call/pact — en tant que le Revenant, arrivé au cercle par son vrai nom. L'invocateur fixe le prix.
tag @a remove rvn.ctr_wait
tag @a[tag=rvn.caller] add rvn.ctr_wait
scoreboard players set @a[tag=rvn.ctr_wait] rvn.pactw 1200
scoreboard players enable @a[tag=rvn.ctr_wait] rvn.order
tag @s add rvn.pact_wait
tellraw @a[tag=rvn.ctr_wait] ["\n",{"text":"────────────────────","color":"#24474A"}]
tellraw @a[tag=rvn.ctr_wait] [{"text":"  ","color":"#2E8A8A"},{"translate": "rvn.pact.head", "fallback": "THE PACT", "color": "#6FECDE", "bold": true}]
tellraw @a[tag=rvn.ctr_wait] [{"text":"  ","color":"#2E8A8A"},{"translate": "rvn.pact.offer", "fallback": "It came. It will serve you, for a price. Name it.", "color": "gray", "italic": true}]
tellraw @a[tag=rvn.ctr_wait] ["  ",{"translate": "rvn.pact.p_lvl", "fallback": "[10 levels · one day]", "color": "#9FE8DE", "clickEvent": {"action": "run_command", "value": "/trigger rvn.order set 11"}, "hoverEvent": {"action": "show_text", "contents": {"translate": "rvn.pact.p_lvl_h", "fallback": "Pay 10 experience levels. The Pact holds for one day (20 minutes)."}}},"  ",{"translate": "rvn.pact.p_blood", "fallback": "[Your blood · three days]", "color": "#C0504D", "clickEvent": {"action": "run_command", "value": "/trigger rvn.order set 12"}, "hoverEvent": {"action": "show_text", "contents": {"translate": "rvn.pact.p_blood_h", "fallback": "Lose 3 hearts while the Pact holds. It lasts three days (one hour)."}}}]
tellraw @a[tag=rvn.ctr_wait] [{"text":"────────────────────","color":"#24474A"}]
title @s actionbar {"translate": "rvn.pact.waiting", "fallback": "Your caller is naming the price of the Pact...", "color": "#6FECDE"}
tag @a remove rvn.caller
