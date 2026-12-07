# rvn:origin/new_id — distribue 1, 2, 3... au premier Revenant, au deuxième, etc.
scoreboard players add #next rvn.id 1
scoreboard players operation @s rvn.id = #next rvn.id
