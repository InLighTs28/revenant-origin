# rvn:legion/arise — touche Active 3 près d'un écho. Choisit MON écho le plus proche.
scoreboard players operation #me rvn.tmp = @s rvn.id
execute as @e[type=minecraft:marker,tag=rvn.echo,distance=..6] if score @s rvn.eown = #me rvn.tmp run tag @s add rvn.emine
tag @e[type=minecraft:marker,tag=rvn.emine,sort=nearest,limit=1] add rvn.esel
tag @e[type=minecraft:marker,tag=rvn.emine] remove rvn.emine
execute unless entity @e[tag=rvn.esel] run return run title @s actionbar {"translate":"rvn.msg.no_echo","fallback":"This echo is not yours.","color":"dark_gray"}
# Place dans l'Ossuaire ?
function rvn:legion/count
execute if score #oss rvn.tmp >= #cap rvn.tmp run tag @e[tag=rvn.esel] remove rvn.esel
execute if score #oss rvn.tmp >= #cap rvn.tmp run return run title @s actionbar {"translate":"rvn.msg.oss_full","fallback":"Your Ossuary is full.","color":"dark_purple"}
# Coût et chance selon la classe.
execute store result score #c rvn.tmp run scoreboard players get @e[tag=rvn.esel,limit=1] rvn.ecls
execute if score #c rvn.tmp matches 1 run scoreboard players set #cost rvn.tmp 3
execute if score #c rvn.tmp matches 2 run scoreboard players set #cost rvn.tmp 4
execute if score #c rvn.tmp matches 3 run scoreboard players set #cost rvn.tmp 8
execute if score #c rvn.tmp matches 4 run scoreboard players set #cost rvn.tmp 30
execute if score #c rvn.tmp matches 5 run scoreboard players set #cost rvn.tmp 30
execute if score #c rvn.tmp matches 6 run scoreboard players set #cost rvn.tmp 30
execute if score #c rvn.tmp matches 7 run scoreboard players set #cost rvn.tmp 30
execute if score #c rvn.tmp matches 1 run scoreboard players set #ch rvn.tmp 70
execute if score #c rvn.tmp matches 2 run scoreboard players set #ch rvn.tmp 60
execute if score #c rvn.tmp matches 3 run scoreboard players set #ch rvn.tmp 40
execute if score #c rvn.tmp matches 4 run scoreboard players set #ch rvn.tmp 25
execute if score #c rvn.tmp matches 5 run scoreboard players set #ch rvn.tmp 25
execute if score #c rvn.tmp matches 6 run scoreboard players set #ch rvn.tmp 25
execute if score #c rvn.tmp matches 7 run scoreboard players set #ch rvn.tmp 25
execute if score @s rvn.souls < #cost rvn.tmp run tag @e[tag=rvn.esel] remove rvn.esel
execute if score @s rvn.souls < #cost rvn.tmp run return run title @s actionbar {"translate":"rvn.msg.arise_poor","fallback":"Not enough carried souls to raise this shadow.","color":"dark_gray"}
scoreboard players operation @s rvn.souls -= #cost rvn.tmp
scoreboard players operation #b rvn.tmp = @s rvn.emp
scoreboard players set #5 rvn.tmp 5
scoreboard players operation #b rvn.tmp *= #5 rvn.tmp
scoreboard players operation #ch rvn.tmp += #b rvn.tmp
execute if predicate rvn:soul_valley run scoreboard players add #ch rvn.tmp 10
execute if entity @s[tag=rvn.p_call] run scoreboard players add #ch rvn.tmp 15
# Le jet : un nombre de 0 à 99 ; réussite s'il est sous la chance.
execute store result score #r rvn.tmp run random value 0..99
execute if score #r rvn.tmp < #ch rvn.tmp run return run function rvn:legion/arise_ok
function rvn:legion/arise_fail
