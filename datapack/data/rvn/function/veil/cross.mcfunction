# rvn:veil/cross — Accroupi + Active 2. Dans les Confins : on rentre. Ailleurs : on part (5 âmes).
# Gratuit dans une vallée des âmes (le voile y est mince) ou avec le nœud « Voile mince ».
execute if dimension rvn:ashen_reach run return run function rvn:breach/menu
execute if predicate rvn:soul_valley run return run function rvn:veil/enter
execute if entity @s[tag=rvn.p_veil] run return run function rvn:veil/enter
execute if score @s rvn.souls matches ..4 run return run title @s actionbar {"translate":"rvn.msg.cross_cost","fallback":"Crossing the veil costs 5 carried souls.","color":"dark_gray"}
scoreboard players remove @s rvn.souls 5
function rvn:veil/enter
