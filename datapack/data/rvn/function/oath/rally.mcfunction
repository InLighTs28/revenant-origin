# rvn:oath/rally — toutes MES ombres viennent à moi, renforcées 8 s.
scoreboard players operation #me rvn.tmp = @s rvn.id
execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run tag @s add rvn.rally
execute unless entity @e[tag=rvn.rally] run return run title @s actionbar {"translate":"rvn.msg.no_shadow","fallback":"No shadow walks with you.","color":"#B49AF0"}
execute as @e[tag=rvn.rally] at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.6 0.3 0.03 10
tp @e[tag=rvn.rally] @s
effect give @e[tag=rvn.rally] minecraft:strength 8 0
effect give @e[tag=rvn.rally] minecraft:speed 8 0
execute at @s run particle minecraft:sculk_soul ~ ~1 ~ 1 0.6 1 0.05 30
playsound minecraft:entity.warden.roar player @a ~ ~ ~ 0.4 1.8
tag @e[tag=rvn.rally] remove rvn.rally
