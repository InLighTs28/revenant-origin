tag @s remove rvn.ctr_wait
tellraw @s {"translate": "rvn.terms.refused", "fallback": "You refuse its terms. It turns away.", "color": "dark_gray", "italic": true}
tellraw @a[tag=rvn.pact_wait] {"translate": "rvn.terms.refused_r", "fallback": "Your terms were refused. You owe nothing.", "color": "dark_gray"}
tag @a remove rvn.pact_wait
