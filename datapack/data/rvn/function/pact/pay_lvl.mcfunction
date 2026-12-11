execute unless entity @s[level=10..] run return run tellraw @s {"translate": "rvn.pact.poor", "fallback": "You do not have 10 levels to give.", "color": "dark_gray"}
xp add @s -10 levels
scoreboard players set #len rvn.tmp 24000
function rvn:pact/seal
