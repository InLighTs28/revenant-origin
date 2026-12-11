# rvn:pact/terms — en tant que le Revenant ; rvn.menu = 85, 86 ou 87.
execute unless entity @s[tag=rvn.pact_wait] run return run scoreboard players set @s rvn.menu 0
execute if score @s rvn.menu matches 85 run scoreboard players set @s rvn.pdem 1
execute if score @s rvn.menu matches 86 run scoreboard players set @s rvn.pdem 2
execute if score @s rvn.menu matches 87 run scoreboard players set @s rvn.pdem 3
scoreboard players set @s rvn.menu 0
scoreboard players enable @a[tag=rvn.ctr_wait] rvn.order
tellraw @a[tag=rvn.ctr_wait] ["\n",{"text":"────────────────────","color":"#24474A"}]
tellraw @a[tag=rvn.ctr_wait] [{"text":"  ","color":"#2E8A8A"},{"translate": "rvn.pact.head", "fallback": "THE PACT", "color": "#6FECDE", "bold": true}]
execute if score @s rvn.pdem matches 1 run tellraw @a[tag=rvn.ctr_wait] [{"text":"  ","color":"#2E8A8A"},{"translate": "rvn.terms.c1", "fallback": "It demands 10 of your levels. It will serve you for one day.", "color": "gray", "italic": true}]
execute if score @s rvn.pdem matches 2 run tellraw @a[tag=rvn.ctr_wait] [{"text":"  ","color":"#2E8A8A"},{"translate": "rvn.terms.c2", "fallback": "It demands 3 of your hearts. It will serve you for three days.", "color": "gray", "italic": true}]
execute if score @s rvn.pdem matches 3 run tellraw @a[tag=rvn.ctr_wait] [{"text":"  ","color":"#2E8A8A"},{"translate": "rvn.terms.c3", "fallback": "It asks nothing now. But if you die while it serves you, your soul is its own.", "color": "gray", "italic": true}]
tellraw @a[tag=rvn.ctr_wait] ["  ",{"translate": "rvn.terms.accept", "fallback": "[Accept]", "color": "#9FE8DE", "clickEvent": {"action": "run_command", "value": "/trigger rvn.order set 11"}, "hoverEvent": {"action": "show_text", "contents": {"translate": "rvn.terms.accept_h", "fallback": "Seal the Pact on these terms."}}},"  ",{"translate": "rvn.terms.refuse", "fallback": "[Refuse]", "color": "dark_gray", "clickEvent": {"action": "run_command", "value": "/trigger rvn.order set 13"}, "hoverEvent": {"action": "show_text", "contents": {"translate": "rvn.terms.refuse_h", "fallback": "No Pact. It leaves, owing nothing."}}}]
tellraw @a[tag=rvn.ctr_wait] [{"text":"────────────────────","color":"#24474A"}]
tellraw @s {"translate": "rvn.terms.sent", "fallback": "Your terms are spoken. Now they choose.", "color": "#9FE8DE", "italic": true}
