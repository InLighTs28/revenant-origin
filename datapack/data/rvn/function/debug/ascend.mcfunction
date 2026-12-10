# rvn:debug/ascend {n} — Emprise V, puis +n rangs d'Ascension (gratuits).
scoreboard players set @s rvn.emp 5
$scoreboard players add @s rvn.asc $(n)
function rvn:ascend/apply
function rvn:ascend/titles
tellraw @s [{"text":"Ascension → ","color":"gray"},{"score":{"name":"@s","objective":"rvn.asc"},"color":"aqua"},{"text":" · tier ","color":"gray"},{"score":{"name":"@s","objective":"rvn.asct"},"color":"aqua"}]
