# rvn:fig/state — toutes les 10 ticks : les marques d'état suivent l'état réel.
execute if score @s rvn.anchor matches ..999 unless entity @s[tag=rvn.f_fade1] run function rvn:fig/on_fade1
execute unless score @s rvn.anchor matches ..999 if entity @s[tag=rvn.f_fade1] run function rvn:fig/off_fade1
execute if score @s rvn.anchor matches ..399 unless entity @s[tag=rvn.f_fade2] run function rvn:fig/on_fade2
execute unless score @s rvn.anchor matches ..399 if entity @s[tag=rvn.f_fade2] run function rvn:fig/off_fade2
execute if score @s rvn.undone matches 1.. unless entity @s[tag=rvn.f_undone] run function rvn:fig/on_undone
execute unless score @s rvn.undone matches 1.. if entity @s[tag=rvn.f_undone] run function rvn:fig/off_undone
execute if score @s rvn.reform matches 1.. unless entity @s[tag=rvn.f_reform] run function rvn:fig/on_reform
execute unless score @s rvn.reform matches 1.. if entity @s[tag=rvn.f_reform] run function rvn:fig/off_reform
execute if score @s rvn.call matches 1.. unless entity @s[tag=rvn.f_call] run function rvn:fig/on_call
execute unless score @s rvn.call matches 1.. if entity @s[tag=rvn.f_call] run function rvn:fig/off_call
execute if entity @s[tag=rvn.sun] unless entity @s[tag=rvn.f_sun] run function rvn:fig/on_sun
execute unless entity @s[tag=rvn.sun] if entity @s[tag=rvn.f_sun] run function rvn:fig/off_sun
execute if entity @s[tag=rvn.melded] unless entity @s[tag=rvn.f_meld] run function rvn:fig/on_meld
execute unless entity @s[tag=rvn.melded] if entity @s[tag=rvn.f_meld] run function rvn:fig/off_meld
