# rvn:name/drop_here — en tant que le Revenant, à l'endroit voulu : une Empreinte au sol.
execute store result storage rvn:tmp nm.s int 1 run scoreboard players get @s rvn.seal
function rvn:name/give_m with storage rvn:tmp nm
