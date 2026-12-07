# rvn:judgment/end — fin du duel pour le lanceur : retour au point mémorisé.
tag @s remove rvn.judging
scoreboard players set @s rvn.jt 0
execute if dimension rvn:ashen_reach run function rvn:veil/back
