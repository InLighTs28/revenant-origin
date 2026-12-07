# rvn:vessel/to_shade — on vient de retirer la dernière pièce.
playsound minecraft:particle.soul_escape player @a ~ ~ ~ 1 0.6
title @s actionbar {"translate":"rvn.msg.shade","fallback":"You are only a Shade now. Find iron.","color":"aqua"}
advancement grant @s only rvn:revenant/shade
