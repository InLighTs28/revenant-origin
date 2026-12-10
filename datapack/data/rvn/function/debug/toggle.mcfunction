# rvn:debug/toggle {t} — allume ou éteint une étiquette de nœud (pour tester sans passer par l'arbre).
$execute store success score #had rvn.tmp if entity @s[tag=$(t)]
$execute if score #had rvn.tmp matches 1 run tag @s remove $(t)
$execute if score #had rvn.tmp matches 0 run tag @s add $(t)
$execute if entity @s[tag=$(t)] run tellraw @s {"text":"$(t) : ON","color":"green"}
$execute unless entity @s[tag=$(t)] run tellraw @s {"text":"$(t) : OFF","color":"red"}
