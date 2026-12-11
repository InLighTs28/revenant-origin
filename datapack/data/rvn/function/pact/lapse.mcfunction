tag @s remove rvn.ctr_wait
tellraw @s {"translate": "rvn.pact.lapse", "fallback": "You named no price. The circle goes cold.", "color": "dark_gray", "italic": true}
tellraw @a[tag=rvn.pact_wait] {"translate": "rvn.pact.lapse_r", "fallback": "No price was named. You owe nothing.", "color": "dark_gray"}
tag @a remove rvn.pact_wait
tag @a remove rvn.pact_wait
