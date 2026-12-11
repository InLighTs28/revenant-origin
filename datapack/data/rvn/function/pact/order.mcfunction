# rvn:pact/order — en tant qu'un joueur qui a cliqué (rvn.order).
execute if entity @s[tag=rvn.ctr_wait] if score @s rvn.order matches 11 run function rvn:pact/pay_lvl
execute if entity @s[tag=rvn.ctr_wait] if score @s rvn.order matches 12 run function rvn:pact/pay_blood
execute if entity @s[tag=rvn.ctr] unless entity @a[tag=rvn.bound_c] if score @s rvn.order matches 1..5 run tellraw @s {"translate": "rvn.pact.away", "fallback": "It is beyond your reach right now.", "color": "dark_gray"}
execute if entity @s[tag=rvn.ctr] if entity @a[tag=rvn.bound_c] if score @s rvn.order matches 1 run function rvn:pact/o_come
execute if entity @s[tag=rvn.ctr] if entity @a[tag=rvn.bound_c] if score @s rvn.order matches 2 run function rvn:pact/o_guard
execute if entity @s[tag=rvn.ctr] if entity @a[tag=rvn.bound_c] if score @s rvn.order matches 3 run function rvn:pact/o_reap
execute if entity @s[tag=rvn.ctr] if entity @a[tag=rvn.bound_c] if score @s rvn.order matches 4 run function rvn:pact/o_say
execute if entity @s[tag=rvn.ctr] if entity @a[tag=rvn.bound_c] if score @s rvn.order matches 5 run function rvn:pact/o_free
scoreboard players set @s rvn.order 0
scoreboard players enable @s rvn.order
