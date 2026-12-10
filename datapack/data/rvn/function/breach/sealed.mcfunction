# rvn:breach/sealed — encore en train de se reformer.
scoreboard players operation #s rvn.tmp = @s rvn.reform
scoreboard players add #s rvn.tmp 19
scoreboard players set #20 rvn.tmp 20
scoreboard players operation #s rvn.tmp /= #20 rvn.tmp
title @s actionbar [{"translate":"rvn.msg.sealed","fallback":"Your form is still gathering. The Breach opens in %s s.","color":"dark_gray","with":[{"score":{"name":"#s","objective":"rvn.tmp"},"color":"aqua"}]}]
