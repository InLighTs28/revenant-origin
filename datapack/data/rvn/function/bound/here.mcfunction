# rvn:bound/here — lie le Revenant au monde où il se tient (après un appel).
execute if dimension minecraft:overworld run function rvn:bound/set_o
execute if dimension minecraft:the_nether run function rvn:bound/set_n
execute if dimension minecraft:the_end run function rvn:bound/set_e
tag @s add rvn.vtp
