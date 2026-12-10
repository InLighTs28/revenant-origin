# rvn:debug/max — tout au maximum : Emprise V, Ascension 250, armure de netherite, Ossuaire plein,
# les quatre légendes, la Marée chargée. Le serment, lui, se choisit avec les boutons « Serment ».
scoreboard players set @s rvn.emp 5
scoreboard players set @s rvn.asc 250
function rvn:ascend/apply
function rvn:debug/kit {m:"netherite"}
scoreboard players set @s rvn.anchor 2000
scoreboard players add @s rvn.bank 5000
function rvn:debug/ossuary
function rvn:debug/legends
tellraw @s {"translate":"rvn.dbg.max_ok","fallback":"Everything at maximum. Now pick an oath.","color":"gold"}
