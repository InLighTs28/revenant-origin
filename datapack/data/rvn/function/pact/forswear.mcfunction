# rvn:pact/forswear — en tant que le Revenant : il rompt le Pacte.
scoreboard players operation #h rvn.tmp = @s rvn.souls
scoreboard players set #two rvn.tmp 2
scoreboard players operation #h rvn.tmp /= #two rvn.tmp
scoreboard players operation @s rvn.souls -= #h rvn.tmp
effect give @s minecraft:weakness 300 1
scoreboard players set @s rvn.forsw 24000
playsound minecraft:entity.wither.break_block player @a ~ ~ ~ 0.6 0.6
tellraw @s {"translate": "rvn.pact.forsworn", "fallback": "Oathbreaker. Half your souls tear away. No call will reach you for a day.", "color": "dark_red", "italic": true}
tellraw @a[tag=rvn.ctr] {"translate": "rvn.pact.forsworn_c", "fallback": "It broke the Pact. The contract crumbles to ash, and your price returns to you.", "color": "dark_red", "italic": true}
execute as @a[tag=rvn.ctr,tag=!rvn.ctr_blood] run xp add @s 10 levels
function rvn:pact/end
