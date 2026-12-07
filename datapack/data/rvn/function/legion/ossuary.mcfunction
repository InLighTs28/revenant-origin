# rvn:legion/ossuary — affiche le contenu de l'Ossuaire.
function rvn:legion/count
tellraw @s ["\n",{"translate":"rvn.menu.oss_title","fallback":"OSSUARY · %s / %s · active at once: %s","color":"dark_purple","bold":true,"with":[{"score":{"name":"#oss","objective":"rvn.tmp"}},{"score":{"name":"#cap","objective":"rvn.tmp"}},{"score":{"name":"#act","objective":"rvn.tmp"}}]}]
tellraw @s ["  ",{"translate":"rvn.shadow.soldier","fallback":"Soldier","color":"gray"},{"text":" × ","color":"dark_gray"},{"score":{"name":"@s","objective":"rvn.o1"},"color":"white"}]
tellraw @s ["  ",{"translate":"rvn.shadow.tracker","fallback":"Tracker","color":"gray"},{"text":" × ","color":"dark_gray"},{"score":{"name":"@s","objective":"rvn.o2"},"color":"white"}]
tellraw @s ["  ",{"translate":"rvn.shadow.colossus","fallback":"Colossus","color":"gray"},{"text":" × ","color":"dark_gray"},{"score":{"name":"@s","objective":"rvn.o3"},"color":"white"}]
execute if entity @s[tag=rvn.l4] run tellraw @s ["  ",{"text":"★ ","color":"gold"},{"translate":"rvn.shadow.crowned","fallback":"The Ash-Crowned","color":"gold"}]
execute if entity @s[tag=rvn.l5] run tellraw @s ["  ",{"text":"★ ","color":"gold"},{"translate":"rvn.shadow.deafened","fallback":"The Deaf Echo","color":"gold"}]
execute if entity @s[tag=rvn.l6] run tellraw @s ["  ",{"text":"★ ","color":"gold"},{"translate":"rvn.shadow.tide","fallback":"The Dead Tide","color":"gold"}]
execute if entity @s[tag=rvn.l7] run tellraw @s ["  ",{"text":"★ ","color":"gold"},{"translate":"rvn.shadow.wings","fallback":"Wings of the Void","color":"gold"}]
