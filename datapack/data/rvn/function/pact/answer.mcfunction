# rvn:pact/answer — en tant que le Revenant ; rvn.menu = 81 (obéir) ou 82 (se parjurer).
execute unless entity @s[tag=rvn.bound_c] run return run scoreboard players set @s rvn.menu 0
execute if score @s rvn.menu matches 81 run tellraw @a[tag=rvn.ctr] {"translate": "rvn.pact.obeyed", "fallback": "It bows its head. It will obey.", "color": "#9FE8DE", "italic": true}
execute if score @s rvn.menu matches 81 run tellraw @s {"translate": "rvn.pact.obeyed_r", "fallback": "You bow to the contract.", "color": "gray"}
execute if score @s rvn.menu matches 82 run function rvn:pact/forswear
scoreboard players set @s rvn.menu 0
