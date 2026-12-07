# rvn:anchor/tick — l'Ancrage, de 0 à 2000 (2000 = 100 %, 20 points = 1 %).
# Ombre : -1 tous les 2 ticks (= -0,5 %/s, 200 s de marge), +2/tick de plus au soleil (≈ -2,5 %/s).
# Armure ou royaume : +2/tick. Possession (tag rvn.possessing posé par rvn:core) : rien ne bouge.
# Nœud « Ancrage profond » (tag rvn.p_deep) : jamais de perte hors du soleil.
execute if entity @s[tag=rvn.possessing] run return 0
execute if dimension rvn:ashen_reach run return run function rvn:anchor/regen
execute if score @s rvn.vessel matches 1.. run return run function rvn:anchor/regen
execute store result score #t rvn.tmp run time query gametime
scoreboard players operation #t rvn.tmp %= #2 rvn.tmp
execute if score #t rvn.tmp matches 0 unless entity @s[tag=rvn.p_deep] run scoreboard players remove @s rvn.anchor 1
execute if entity @s[tag=rvn.sun] run scoreboard players remove @s rvn.anchor 2
execute if score @s rvn.anchor matches ..0 run function rvn:anchor/torn
