# rvn:smash/resolve — le rayon d'Apoli a tagué les cibles (rvn.smash_hit). On compte et on frappe.
# Dégâts ×10 pour garder une décimale : 50 + 10 × Emprise ; ×1,5 si une seule cible.
execute store result score #n rvn.tmp if entity @e[tag=rvn.smash_hit]
scoreboard players operation #d rvn.tmp = @s rvn.emp
scoreboard players set #10 rvn.tmp 10
scoreboard players operation #d rvn.tmp *= #10 rvn.tmp
scoreboard players add #d rvn.tmp 50
execute if score #n rvn.tmp matches 1 run scoreboard players set #3 rvn.tmp 3
execute if score #n rvn.tmp matches 1 run scoreboard players operation #d rvn.tmp *= #3 rvn.tmp
execute if score #n rvn.tmp matches 1 run scoreboard players operation #d rvn.tmp /= #2 rvn.tmp
execute store result storage rvn:tmp smash.d float 0.1 run scoreboard players get #d rvn.tmp
function rvn:smash/hit with storage rvn:tmp smash
execute if score #n rvn.tmp matches 1.. run function rvn:tide/hit
execute as @e[tag=rvn.smash_hit] at @s run particle minecraft:sweep_attack ~ ~1 ~ 0 0 0 0 1
tag @e[tag=rvn.smash_hit] remove rvn.smash_hit
tag @s remove rvn.caster
