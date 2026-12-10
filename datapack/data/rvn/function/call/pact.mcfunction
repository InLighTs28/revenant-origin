# rvn:call/pact — le vrai nom : la promesse est tenue.
effect give @a[tag=rvn.caller] minecraft:strength 300 0
effect give @a[tag=rvn.caller] minecraft:resistance 300 0
effect give @a[tag=rvn.caller] minecraft:regeneration 30 1
tellraw @a[tag=rvn.caller] [{"translate":"rvn.call.kept","fallback":"It came, and it kept its promise. Power runs through you.","color":"#6FECDE","italic":true}]
scoreboard players add @s rvn.souls 10
function rvn:souls/clamp
title @s actionbar {"translate":"rvn.call.tithe","fallback":"Bound by your name. The pact pays you 10 souls.","color":"#6FECDE"}
tag @a remove rvn.caller
