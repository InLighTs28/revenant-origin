# rvn:origin/welcome_now — message d'accueil : ton nom brûle en toi, illisible.
function rvn:name/ensure
tellraw @s ["",{"text":"\n☠ ","color":"dark_gray"},{"translate":"rvn.msg.welcome1","fallback":"The grey had no feast hall. You refused to fade.","color":"gray","italic":true}]
tellraw @s {"translate":"rvn.name.w1","fallback":"Your living name is ash. Your true name burns in you, and no tongue can hold it:","color":"gray"}
execute if score @s rvn.nlen matches 4 if score @s rvn.nhue matches 0 run tellraw @s [{"text":"   "},{"text": "ᚱᚢᚾᛖ", "obfuscated": true, "color": "#B8B2A6", "bold": true}]
execute if score @s rvn.nlen matches 4 if score @s rvn.nhue matches 1 run tellraw @s [{"text":"   "},{"text": "ᚱᚢᚾᛖ", "obfuscated": true, "color": "#6FECDE", "bold": true}]
execute if score @s rvn.nlen matches 4 if score @s rvn.nhue matches 2 run tellraw @s [{"text":"   "},{"text": "ᚱᚢᚾᛖ", "obfuscated": true, "color": "#C0504D", "bold": true}]
execute if score @s rvn.nlen matches 4 if score @s rvn.nhue matches 3 run tellraw @s [{"text":"   "},{"text": "ᚱᚢᚾᛖ", "obfuscated": true, "color": "#9A6FE0", "bold": true}]
execute if score @s rvn.nlen matches 7 if score @s rvn.nhue matches 0 run tellraw @s [{"text":"   "},{"text": "ᚱᚢᚾᛖᛋᚷᚹ", "obfuscated": true, "color": "#B8B2A6", "bold": true}]
execute if score @s rvn.nlen matches 7 if score @s rvn.nhue matches 1 run tellraw @s [{"text":"   "},{"text": "ᚱᚢᚾᛖᛋᚷᚹ", "obfuscated": true, "color": "#6FECDE", "bold": true}]
execute if score @s rvn.nlen matches 7 if score @s rvn.nhue matches 2 run tellraw @s [{"text":"   "},{"text": "ᚱᚢᚾᛖᛋᚷᚹ", "obfuscated": true, "color": "#C0504D", "bold": true}]
execute if score @s rvn.nlen matches 7 if score @s rvn.nhue matches 3 run tellraw @s [{"text":"   "},{"text": "ᚱᚢᚾᛖᛋᚷᚹ", "obfuscated": true, "color": "#9A6FE0", "bold": true}]
tellraw @s {"translate":"rvn.name.w2","fallback":"Give it a shape at your Altar. Only its Marks can carry it to the living.","color":"dark_gray"}
tellraw @s [{"translate":"rvn.msg.welcome3","fallback":"Put on the husk of iron, or fade. Sneak + secondary power: cross the veil.","color":"dark_gray"}]
playsound minecraft:ambient.soul_sand_valley.mood player @s ~ ~ ~ 1 0.6
