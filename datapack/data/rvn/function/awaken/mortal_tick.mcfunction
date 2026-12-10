# rvn:awaken/mortal_tick — chaque tick, pour un Mortel : seulement s'il est en pleine cinématique d'éveil.
execute if score @s rvn.cinek matches 1.. run function rvn:cine/tick
