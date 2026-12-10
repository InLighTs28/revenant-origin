# rvn:usurp/ok — en tant que le Revenant : la possession prend, pour #du ticks.
scoreboard players operation @s rvn.ust = #du rvn.tmp
title @s actionbar [{"translate":"rvn.msg.usurp_ok","fallback":"You slip inside. It will hold you %s s (chance was %s%%).","color":"aqua","with":[{"score":{"name":"#ds","objective":"rvn.tmp"},"color":"white"},{"score":{"name":"#ch","objective":"rvn.tmp"},"color":"white"}]}]
