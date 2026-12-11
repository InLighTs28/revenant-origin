# rvn:pact/accept — en tant que l'invocateur : il accepte les termes du Revenant.
execute unless score @p[tag=rvn.pact_wait] rvn.pdem matches 1.. run return run tellraw @s {"translate": "rvn.terms.notyet", "fallback": "It has not named its terms yet.", "color": "dark_gray"}
execute if score @p[tag=rvn.pact_wait] rvn.pdem matches 1 run return run function rvn:pact/pay_lvl
execute if score @p[tag=rvn.pact_wait] rvn.pdem matches 2 run return run function rvn:pact/pay_blood
tag @s add rvn.ctr_soul
scoreboard players set #len rvn.tmp 24000
function rvn:pact/seal
