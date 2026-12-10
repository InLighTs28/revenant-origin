# rvn:npc/reap — un petit invocateur a payé.
advancement revoke @s only rvn:internal/npc_kill
execute unless score @s rvn.npcf matches 1.. run return 0
scoreboard players set @s rvn.npcf 0
scoreboard players add @s rvn.souls 10
function rvn:souls/clamp
title @s actionbar {"translate":"rvn.call.npc_paid","fallback":"The false summoner has paid: 10 souls.","color":"dark_red"}
