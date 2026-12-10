# rvn:call/forge — le Revenant a pris l'âme d'un invocateur parjure : il en trempe son Enveloppe.
advancement revoke @s only rvn:internal/forfeit_kill
execute unless score @s rvn.forft matches 1.. run return 0
tag @a remove rvn.forfeit
scoreboard players set @s rvn.forft 0
scoreboard players add @s rvn.souls 25
function rvn:souls/clamp
execute if score @s rvn.forge matches ..4 run scoreboard players add @s rvn.forge 1
function rvn:call/forge_apply
title @s actionbar [{"translate":"rvn.call.forged","fallback":"A false summoner's soul tempers your Vessel (%s/5).","color":"dark_red","with":[{"score":{"name":"@s","objective":"rvn.forge"}}]}]
playsound minecraft:block.anvil.use player @s ~ ~ ~ 1 0.5
