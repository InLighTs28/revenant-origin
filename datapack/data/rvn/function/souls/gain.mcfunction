# rvn:souls/gain {n} — ajoute n âmes portées. Fonction « macro » : les lignes en $ reçoivent $(n).
# Appelée par le pouvoir rvn:souls (apoli:self_action_on_kill).
# Anti-farm (règle R5) : au-delà de 30 petites âmes récentes, 2 chances sur 3 de n'avoir rien.
# rvn.reap redescend de 1 toutes les 10 s (voir tick/player).
$execute if score #one rvn.tmp matches $(n) run scoreboard players add @s rvn.reap 1
$execute if score #one rvn.tmp matches $(n) if score @s rvn.reap matches 31.. store result score #r rvn.tmp run random value 0..2
$execute if score #one rvn.tmp matches $(n) if score @s rvn.reap matches 31.. unless score #r rvn.tmp matches 0 run return run title @s actionbar {"translate":"rvn.msg.stale","fallback":"These souls are thin and worn. Hunt elsewhere.","color":"dark_gray"}
$scoreboard players add @s rvn.souls $(n)
# Nœud « Moisson nocturne » : +1 âme la nuit.
execute if entity @s[tag=rvn.p_night] if predicate rvn:night run scoreboard players add @s rvn.souls 1
# Dernier Règne (Emprise 5) : en Forteresse, chaque âme compte double.
$execute if score @s rvn.emp matches 5.. if score @s rvn.vessel matches 4 run scoreboard players add @s rvn.souls $(n)
function rvn:souls/clamp
advancement grant @s only rvn:revenant/first_soul
execute if score @s rvn.preap matches 1.. run xp add @a[tag=rvn.ctr] 4 points
