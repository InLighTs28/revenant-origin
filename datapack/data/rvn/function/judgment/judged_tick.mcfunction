# rvn:judgment/judged_tick — en tant que chaque cible jugée (joueur ou créature).
# Elle compte son propre temps : si le lanceur meurt ou se déconnecte, elle rentre quand même.
scoreboard players remove @s rvn.jt 1
execute if score @s rvn.jt matches ..0 run function rvn:judgment/release
