# rvn:judgment/caster_tick — le lanceur compte les 10 s, puis rentre.
scoreboard players remove @s rvn.jt 1
execute if score @s rvn.jt matches 0 run function rvn:judgment/end
