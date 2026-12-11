# rvn:tick/player — chaque tick, en tant que chaque Revenant.
# Appelée par le pouvoir rvn:core (apoli:action_over_time, interval 1).
function rvn:vessel/count
function rvn:anchor/tick
function rvn:tide/tick
function rvn:shell/tick
execute if score @s rvn.jcd matches 1.. run scoreboard players remove @s rvn.jcd 1
execute if score @s rvn.jt matches 1.. run function rvn:judgment/caster_tick
execute if dimension rvn:ashen_reach run function rvn:reach/tick
execute unless dimension rvn:ashen_reach run scoreboard players set @s rvn.rtick 0
execute unless dimension rvn:ashen_reach run tag @s remove rvn.at_altar
scoreboard players enable @s rvn.menu
execute if score @s rvn.menu matches 1.. run function rvn:altar/click
# Toutes les 10 s : l'anti-farm se détend, la Légion coûte son entretien.
execute store result score #t rvn.tmp run time query gametime
scoreboard players set #200 rvn.tmp 200
scoreboard players operation #t rvn.tmp %= #200 rvn.tmp
execute if score #t rvn.tmp matches 0 if score @s rvn.reap matches 1.. run scoreboard players remove @s rvn.reap 1
execute if score #t rvn.tmp matches 0 run function rvn:legion/upkeep
function rvn:hud/sync
# Les tags « pont » posés par Apoli (rvn.sun, rvn.possessing) ne valent que pour ce tick.
tag @s remove rvn.sun
tag @s remove rvn.possessing
execute if entity @s[tag=rvn.c_iron,advancements={rvn:revenant/oath_iron=false}] run advancement grant @s only rvn:revenant/oath_iron
execute if entity @s[tag=rvn.c_shadow,advancements={rvn:revenant/oath_shadow=false}] run advancement grant @s only rvn:revenant/oath_shadow
execute if entity @s[tag=rvn.c_veil,advancements={rvn:revenant/oath_veil=false}] run advancement grant @s only rvn:revenant/oath_veil
execute if entity @s[tag=rvn.c_vigil,advancements={rvn:revenant/oath_vigil=false}] run advancement grant @s only rvn:revenant/oath_vigil
execute if entity @s[tag=rvn.c_shroud,advancements={rvn:revenant/oath_shroud=false}] run advancement grant @s only rvn:revenant/oath_shroud
execute if entity @e[type=minecraft:husk,tag=rvn.dummy,distance=..12] run function rvn:debug/dummy_hud
execute if score @s rvn.meld matches 1.. run scoreboard players remove @s rvn.meld 1
execute if entity @s[tag=rvn.melded] if score @s rvn.meld matches ..0 run function rvn:shroud/unmeld
execute if entity @s[tag=rvn.melded] if score @s rvn.meld matches 1.. run particle minecraft:smoke ~ ~0.2 ~ 0.2 0.1 0.2 0.0 1 normal @a[distance=0.1..]
execute if score @s rvn.reform matches 1.. run scoreboard players remove @s rvn.reform 1
execute if score @s rvn.reform matches 1 run title @s actionbar {"translate":"rvn.msg.reformed","fallback":"Your form holds again. The Breach will open.","color":"dark_aqua"}
function rvn:bound/check
execute store result score #g rvn.tmp run time query gametime
scoreboard players set #40 rvn.tmp 40
scoreboard players operation #g rvn.tmp %= #40 rvn.tmp
execute if score #g rvn.tmp matches 0 unless dimension rvn:ashen_reach unless block ~ ~ ~ #minecraft:portals if entity @s[nbt={OnGround:1b}] run function rvn:breach/snap_id
execute if score #g rvn.tmp matches 0 run attribute @s minecraft:generic.scale modifier add rvn:revenant 0 add_value
execute if score @s rvn.undone matches 1.. run scoreboard players remove @s rvn.undone 1
execute store result score #fg rvn.tmp run time query gametime
scoreboard players set #f10 rvn.tmp 10
scoreboard players operation #fg rvn.tmp %= #f10 rvn.tmp
execute if score #fg rvn.tmp matches 0 run function rvn:fig/state
execute store result score #c rvn.tmp run time query gametime
scoreboard players set #20 rvn.tmp 20
scoreboard players operation #c rvn.tmp %= #20 rvn.tmp
execute if score #c rvn.tmp matches 0 as @e[type=minecraft:item,nbt={Item:{id:"minecraft:paper"}}] at @s if block ~ ~ ~ minecraft:soul_campfire[lit=true] run function rvn:call/item
execute if score #c rvn.tmp matches 0 as @e[type=minecraft:item,nbt={Item:{id:"minecraft:name_tag"}}] at @s if block ~ ~ ~ minecraft:soul_campfire[lit=true] run function rvn:call/item
execute if score @s rvn.callt matches 1.. run scoreboard players remove @s rvn.callt 1
execute if score @s rvn.callt matches 1 run function rvn:call/close
execute if score @s rvn.forft matches 1.. run scoreboard players remove @s rvn.forft 1
execute if score @s rvn.forft matches 1 run tag @a remove rvn.forfeit
tag @s add rvn.is_rvn
execute store result score #nt rvn.tmp run time query gametime
scoreboard players set #n20 rvn.tmp 20
scoreboard players operation #nt rvn.tmp %= #n20 rvn.tmp
execute if score #nt rvn.tmp matches 0 if dimension minecraft:the_nether run function rvn:nether/tick
execute store result score #nt rvn.tmp run time query gametime
scoreboard players set #n20 rvn.tmp 200
scoreboard players operation #nt rvn.tmp %= #n20 rvn.tmp
execute if score #nt rvn.tmp matches 0 if dimension minecraft:the_nether run function rvn:nether/slow_tick
execute unless dimension minecraft:overworld unless dimension minecraft:the_end store result storage rvn:tmp nt.id int 1 run scoreboard players get @s rvn.id
execute unless dimension minecraft:overworld unless dimension minecraft:the_end run function rvn:npc/if_nether with storage rvn:tmp nt
execute if score @s rvn.npcf matches 1.. run scoreboard players remove @s rvn.npcf 1
execute if score @s rvn.cinek matches 1.. run function rvn:cine/tick
execute if score @s rvn.cinek matches 0 if entity @s[tag=rvn.frozen] run function rvn:cine/unfreeze
execute store result score #h rvn.tmp run time query gametime
scoreboard players set #h20 rvn.tmp 20
scoreboard players operation #h rvn.tmp %= #h20 rvn.tmp
execute if score #h rvn.tmp matches 0 if score @s rvn.cinek matches 0 run function rvn:hint/tick
execute if score #h rvn.tmp matches 0 if score @s rvn.cinek matches 0 if dimension rvn:ashen_reach unless block ~ ~ ~ #rvn:passable unless block ~ ~1 ~ #rvn:passable run function rvn:reach/unstuck
execute if score @s rvn.cd1 matches 1.. run scoreboard players remove @s rvn.cd1 1
execute if score @s rvn.cd2 matches 1.. run scoreboard players remove @s rvn.cd2 1
execute if score @s rvn.cd3 matches 1.. run scoreboard players remove @s rvn.cd3 1
execute if score @s rvn.cd4 matches 1.. run scoreboard players remove @s rvn.cd4 1
scoreboard players add @s rvn.asc 0
execute store result score #u rvn.tmp run time query gametime
scoreboard players set #u20 rvn.tmp 20
scoreboard players operation #u rvn.tmp %= #u20 rvn.tmp
execute if score #u rvn.tmp matches 0 if dimension rvn:ashen_reach run function rvn:reach/unmake
execute store result score #v rvn.tmp run time query gametime
scoreboard players set #v5 rvn.tmp 5
scoreboard players operation #v rvn.tmp %= #v5 rvn.tmp
execute if score #v rvn.tmp matches 0 run function rvn:sight/tick
execute if score #u rvn.tmp matches 0 if dimension rvn:ashen_reach run function rvn:reach/beacon
execute if entity @s[tag=rvn.possessing] if score @s rvn.ust matches 1.. run scoreboard players remove @s rvn.ust 1
execute if dimension rvn:ashen_reach if score @s rvn.cinek matches 0 run function rvn:reach/wisp_near
execute if score #h rvn.tmp matches 0 if dimension rvn:ashen_reach if score @s rvn.cinek matches 0 run function rvn:reach/wisps
execute if entity @s[tag=rvn.bound_c] run function rvn:pact/bound_tick
execute if score @s rvn.forsw matches 1.. run scoreboard players remove @s rvn.forsw 1
