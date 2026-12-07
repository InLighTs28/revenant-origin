# rvn:shell/release — rappui pendant la fenêtre : ce qui reste d'absorption devient du soin.
# On LIT l'absorption restante du joueur (lecture permise, écriture interdite sur un joueur).
execute store result score #a rvn.tmp run data get entity @s AbsorptionAmount
effect clear @s minecraft:absorption
execute if score #a rvn.tmp matches 4.. run effect give @s minecraft:instant_health 1 0 true
execute if score #a rvn.tmp matches 1..3 run effect give @s minecraft:regeneration 3 1 true
scoreboard players set @s rvn.shellt 0
scoreboard players set @s rvn.shellcd 240
playsound minecraft:block.respawn_anchor.deplete player @a ~ ~ ~ 1 1.4
particle minecraft:soul ~ ~1 ~ 0.4 0.6 0.4 0.03 12
