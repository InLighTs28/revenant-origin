# rvn:hint/tick — toutes les secondes : chaque murmure ne se dit qu'une fois (tag rvn.h_<id>).
execute if dimension rvn:ashen_reach unless entity @s[tag=rvn.h_reach] run tellraw @s ["",{"text":"  ✦ ","color":"#2E8A8A"},{"translate":"rvn.hint.reach","fallback":"The deepslate at the heart of the plaza is warm. Touch it.","color":"#8FB8B4","italic":true}]
execute if dimension rvn:ashen_reach unless entity @s[tag=rvn.h_reach] run tag @s add rvn.h_reach
execute unless dimension rvn:ashen_reach if score @s rvn.vessel matches 0 unless entity @s[tag=rvn.h_shade] run tellraw @s ["",{"text":"  ✦ ","color":"#2E8A8A"},{"translate":"rvn.hint.shade","fallback":"Without iron around you, you are only mist. And mist does not last.","color":"#8FB8B4","italic":true}]
execute unless dimension rvn:ashen_reach if score @s rvn.vessel matches 0 unless entity @s[tag=rvn.h_shade] run tag @s add rvn.h_shade
execute if score @s rvn.anchor matches ..1000 unless entity @s[tag=rvn.h_fade] run tellraw @s ["",{"text":"  ✦ ","color":"#2E8A8A"},{"translate":"rvn.hint.fade","fallback":"You are coming apart. Iron holds you together. The Reach mends you.","color":"#8FB8B4","italic":true}]
execute if score @s rvn.anchor matches ..1000 unless entity @s[tag=rvn.h_fade] run tag @s add rvn.h_fade
execute if score @s rvn.souls matches 1.. unless entity @s[tag=rvn.h_souls] run tellraw @s ["",{"text":"  ✦ ","color":"#2E8A8A"},{"translate":"rvn.hint.souls","fallback":"Something clings to you now. What you carry, you can lose. What you lay on the Altar, you keep.","color":"#8FB8B4","italic":true}]
execute if score @s rvn.souls matches 1.. unless entity @s[tag=rvn.h_souls] run tag @s add rvn.h_souls
execute if entity @s[tag=rvn.sun] if score @s rvn.vessel matches ..3 unless entity @s[tag=rvn.h_sun] run tellraw @s ["",{"text":"  ✦ ","color":"#2E8A8A"},{"translate":"rvn.hint.sun","fallback":"The sun eats at what the iron does not cover.","color":"#8FB8B4","italic":true}]
execute if entity @s[tag=rvn.sun] if score @s rvn.vessel matches ..3 unless entity @s[tag=rvn.h_sun] run tag @s add rvn.h_sun
execute if score @s rvn.sight matches 1.. unless dimension rvn:ashen_reach unless entity @s[tag=rvn.h_dark] run tellraw @s ["",{"text":"  ✦ ","color":"#2E8A8A"},{"translate":"rvn.hint.dark","fallback":"In the dark, the living glow. You can see them. They cannot see you seeing.","color":"#8FB8B4","italic":true}]
execute if score @s rvn.sight matches 1.. unless dimension rvn:ashen_reach unless entity @s[tag=rvn.h_dark] run tag @s add rvn.h_dark
execute if score @s rvn.emp matches 2.. unless entity @s[tag=rvn.h_emp2] run tellraw @s ["",{"text":"  ✦ ","color":"#2E8A8A"},{"translate":"rvn.hint.emp2","fallback":"Your Dominion grows. Some doors that were closed are not anymore.","color":"#8FB8B4","italic":true}]
execute if score @s rvn.emp matches 2.. unless entity @s[tag=rvn.h_emp2] run tag @s add rvn.h_emp2
execute if entity @e[type=minecraft:marker,tag=rvn.wisp,distance=..10] unless entity @s[tag=rvn.h_wisp] run tellraw @s ["",{"text":"  ✦ ","color":"#2E8A8A"},{"translate":"rvn.hint.wisp","fallback":"Lost souls drift through the Reach. They come to you if you let them.","color":"#8FB8B4","italic":true}]
execute if entity @e[type=minecraft:marker,tag=rvn.wisp,distance=..10] run tag @s add rvn.h_wisp
