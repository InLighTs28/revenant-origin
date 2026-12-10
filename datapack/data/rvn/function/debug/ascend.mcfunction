# rvn:debug/ascend — Emprise V, +5 rangs d'Ascension (gratuits).
scoreboard players set @s rvn.emp 5
scoreboard players add @s rvn.asc 5
function rvn:ascend/apply
tellraw @s [{"text":"Ascension → ","color":"gray"},{"score":{"name":"@s","objective":"rvn.asc"},"color":"aqua"}]
