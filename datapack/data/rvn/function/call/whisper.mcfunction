# rvn:call/whisper — Autel, 20 âmes déposées : une Empreinte tombe aux pieds d'un vivant au hasard.
execute if score @s rvn.bank matches ..19 run return run tellraw @s {"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}
execute unless entity @a[tag=!rvn.is_rvn] run return run tellraw @s {"translate":"rvn.name.nobody","fallback":"There is no one alive to hear you.","color":"dark_gray"}
scoreboard players remove @s rvn.bank 20
tag @a remove rvn.w_to
tag @r[tag=!rvn.is_rvn] add rvn.w_to
execute at @p[tag=rvn.w_to] run function rvn:name/drop_here
tellraw @a[tag=rvn.w_to] {"translate":"rvn.name.fell","fallback":"Something falls from nowhere at your feet. It is hard to look at.","color":"dark_aqua","italic":true}
execute as @a[tag=rvn.w_to] at @s run playsound minecraft:ambient.soul_sand_valley.additions player @s ~ ~ ~ 1 0.7
tellraw @s {"translate":"rvn.name.whispered","fallback":"Your Mark falls somewhere among the living. You do not know where.","color":"#9FE8DE","italic":true}
tag @a remove rvn.w_to
