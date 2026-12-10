# rvn:nether/tick — toutes les secondes, dans le Nether.
execute if block ~ ~-0.3 ~ #minecraft:soul_speed_blocks run effect give @s minecraft:strength 3 0 true
execute if block ~ ~-0.3 ~ #minecraft:soul_speed_blocks run effect give @s minecraft:resistance 3 0 true
execute unless biome ~ ~ ~ minecraft:soul_sand_valley run effect give @s minecraft:weakness 3 0 true
