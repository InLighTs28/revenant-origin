execute if score #pcome rvn.tmp matches 1.. run return run tellraw @s {"translate": "rvn.pact.come_cd", "fallback": "It is still recovering from the last summons.", "color": "dark_gray"}
scoreboard players set #pcome rvn.tmp 1200
tellraw @s {"translate": "rvn.pact.come_s", "fallback": "You pull on the contract. It is coming.", "color": "#9FE8DE", "italic": true}
execute as @a[tag=rvn.bound_c] run scoreboard players set @s rvn.pcome 100
title @a[tag=rvn.bound_c] times 5 60 10
title @a[tag=rvn.bound_c] title ""
title @a[tag=rvn.bound_c] subtitle {"translate": "rvn.pact.come_r", "fallback": "Your contractor calls. You will be taken in 5 seconds.", "color": "#6FECDE"}
execute as @a[tag=rvn.bound_c] at @s run playsound minecraft:block.chain.break player @s ~ ~ ~ 1 0.5
