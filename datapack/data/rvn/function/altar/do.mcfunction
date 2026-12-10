# rvn:altar/do — aiguillage selon le bouton.
execute if score @s rvn.menu matches 1 run function rvn:altar/deposit
execute if score @s rvn.menu matches 2 run function rvn:altar/raise
execute if score @s rvn.menu matches 11 run function rvn:altar/shape {w:"pillars",cost:20}
execute if score @s rvn.menu matches 12 run function rvn:altar/shape {w:"ring",cost:40}
execute if score @s rvn.menu matches 13 run function rvn:altar/shape {w:"walls",cost:80}
execute if score @s rvn.menu matches 14 if entity @s[tag=rvn.p_throne] run function rvn:altar/shape {w:"throne",cost:150}
execute if score @s rvn.menu matches 21 if entity @s[tag=rvn.p_forge] run function rvn:altar/forge {slot:"head"}
execute if score @s rvn.menu matches 22 if entity @s[tag=rvn.p_forge] run function rvn:altar/forge {slot:"chest"}
execute if score @s rvn.menu matches 23 if entity @s[tag=rvn.p_forge] run function rvn:altar/forge {slot:"legs"}
execute if score @s rvn.menu matches 24 if entity @s[tag=rvn.p_forge] run function rvn:altar/forge {slot:"feet"}
execute if score @s rvn.menu matches 41 if entity @s[tag=rvn.oathed] run function rvn:oath/renounce
execute if score @s rvn.menu matches 31 run function rvn:legion/ossuary
execute if score @s rvn.menu matches 73 run function rvn:call/whisper
execute if score @s rvn.menu matches 51 run function rvn:ascend/try
execute if score @s rvn.menu matches 74 run function rvn:altar/compass
