# rvn:pact/ctr_tick — en tant que le contractant, chaque tick : la dîme, le menu au Contrat.
execute if score @s rvn.ck > @s rvn.ckl as @a[tag=rvn.bound_c] run function rvn:souls/gain {n:1}
scoreboard players operation @s rvn.ckl = @s rvn.ck
execute if predicate rvn:sneaking unless entity @s[tag=rvn.sneak_was] if items entity @s weapon.mainhand minecraft:paper[minecraft:custom_data~{rvn_contract:1}] run function rvn:pact/menu
tag @s remove rvn.sneak_was
execute if predicate rvn:sneaking run tag @s add rvn.sneak_was
