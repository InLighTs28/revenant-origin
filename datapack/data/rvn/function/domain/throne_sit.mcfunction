# rvn:domain/throne_sit — accroupi sur l'assise du trône : 3 s, puis toute la vie revient.
scoreboard players add @s rvn.throne 1
execute if score @s rvn.throne matches 60 run effect give @s minecraft:instant_health 1 3 true
execute if score @s rvn.throne matches 60 run playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 1 0.5
execute if score @s rvn.throne matches 60 run particle minecraft:soul_fire_flame ~ ~1 ~ 0.4 0.8 0.4 0.02 30
execute if score @s rvn.throne matches 61.. run scoreboard players set @s rvn.throne 1200
advancement grant @s only rvn:revenant/throne
