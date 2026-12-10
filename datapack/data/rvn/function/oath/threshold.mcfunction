# rvn:oath/threshold — le palier 2 vient d'être atteint : le Seuil s'ouvre.
tellraw @s ["\n",{"translate":"rvn.msg.threshold1","fallback":"The Threshold opens.","color":"gold","bold":true}]
tellraw @s {"translate":"rvn.msg.threshold2","fallback":"Five oaths wait beyond it: Iron, Shadows, Veil, Vigil, Shroud. Press K and swear one.","color":"#E8E1CF","italic":true}
playsound minecraft:block.beacon.activate player @s ~ ~ ~ 0.6 0.5
playsound minecraft:entity.warden.heartbeat player @s ~ ~ ~ 1 0.6
particle minecraft:soul ~ ~1 ~ 1.5 1 1.5 0.02 40
