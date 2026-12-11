# rvn:pact/seal — en tant que le contractant : le prix est payé.
tag @s remove rvn.ctr_wait
tag @a remove rvn.ctr
tag @s add rvn.ctr
scoreboard players operation @a[tag=rvn.pact_wait] rvn.pact = #len rvn.tmp
tag @a[tag=rvn.pact_wait] add rvn.bound_c
tag @a remove rvn.pact_wait
execute as @a[tag=rvn.bound_c] run function rvn:souls/gain {n:10}
scoreboard players add @s rvn.ck 0
scoreboard players operation @s rvn.ckl = @s rvn.ck
scoreboard players set @s rvn.cdeath 0
give @s minecraft:paper[minecraft:custom_data={rvn_contract:1},minecraft:item_name='{"translate":"rvn.item.contract","fallback":"Sealed Contract","color":"#6FECDE"}',minecraft:lore=['{"translate":"rvn.item.contract_l","fallback":"Sneak with it in hand to give an order.","color":"gray","italic":false}'],minecraft:enchantment_glint_override=true,minecraft:max_stack_size=1]
playsound minecraft:block.end_portal_frame.fill player @a ~ ~ ~ 1 0.5
particle minecraft:soul_fire_flame ~ ~1 ~ 0.6 0.8 0.6 0.04 40
tellraw @s [{"text":"  ","color":"#2E8A8A"},{"translate": "rvn.pact.sealed", "fallback": "Sealed. It is yours to command.", "color": "#6FECDE", "italic": true}]
function rvn:pact/menu
execute as @a[tag=rvn.bound_c] run function rvn:pact/bound_msg
