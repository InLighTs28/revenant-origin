# rvn:call/pact — en tant que le Revenant, arrivé au cercle par son vrai nom : il fixe ses termes.
tag @a remove rvn.ctr_wait
tag @a[tag=rvn.caller] add rvn.ctr_wait
scoreboard players set @a[tag=rvn.ctr_wait] rvn.pactw 2400
tag @s add rvn.pact_wait
scoreboard players set @s rvn.pdem 0
scoreboard players enable @s rvn.menu
tellraw @s ["\n",{"text":"────────────────────","color":"#24474A"}]
tellraw @s [{"text":"  ","color":"#2E8A8A"},{"translate": "rvn.terms.head", "fallback": "NAME YOUR TERMS", "color": "#6FECDE", "bold": true}]
tellraw @s [{"text":"  ","color":"#2E8A8A"},{"translate": "rvn.terms.d", "fallback": "They hold your name. You must serve, but you choose what it costs them.", "color": "gray", "italic": true}]
tellraw @s ["  ",{"translate": "rvn.terms.years", "fallback": "[Years · one day]", "color": "#9FE8DE", "clickEvent": {"action": "run_command", "value": "/trigger rvn.menu set 85"}, "hoverEvent": {"action": "show_text", "contents": {"translate": "rvn.terms.years_h", "fallback": "Demand 10 of their experience levels. The Pact lasts one day (20 min)."}}},"  ",{"translate": "rvn.terms.blood", "fallback": "[Blood · three days]", "color": "#C0504D", "clickEvent": {"action": "run_command", "value": "/trigger rvn.menu set 86"}, "hoverEvent": {"action": "show_text", "contents": {"translate": "rvn.terms.blood_h", "fallback": "Demand 3 of their hearts for as long as the Pact holds: three days (1 h)."}}},"  ",{"translate": "rvn.terms.soul", "fallback": "[A soul · one day]", "color": "#9A6FE0", "clickEvent": {"action": "run_command", "value": "/trigger rvn.menu set 87"}, "hoverEvent": {"action": "show_text", "contents": {"translate": "rvn.terms.soul_h", "fallback": "Nothing now. But if they die while the Pact holds, their soul is yours: +60 instead of +25."}}}]
tellraw @s [{"text":"────────────────────","color":"#24474A"}]
tellraw @a[tag=rvn.ctr_wait] [{"text":"  ","color":"#2E8A8A"},{"translate": "rvn.terms.wait", "fallback": "It has come. It is naming its terms...", "color": "#6FECDE", "italic": true}]
tag @a remove rvn.caller
