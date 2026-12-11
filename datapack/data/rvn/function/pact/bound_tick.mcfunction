# rvn:pact/bound_tick — en tant que le Revenant lié, chaque tick.
scoreboard players remove @s rvn.pact 1
execute if score @s rvn.pact matches ..0 run tellraw @s {"translate":"rvn.pact.expired","fallback":"The Pact has run its course. You are your own again.","color":"#6FECDE","italic":true}
execute if score @s rvn.pact matches ..0 run tellraw @a[tag=rvn.ctr] {"translate":"rvn.pact.expired_c","fallback":"The contract fades in your hands. The Pact is over.","color":"gray","italic":true}
execute if score @s rvn.pact matches ..0 run return run function rvn:pact/end
execute if score @s rvn.pcome matches 1.. run scoreboard players remove @s rvn.pcome 1
execute if score @s rvn.pcome matches 1 run function rvn:pact/come_go
execute if score @s rvn.preap matches 1.. run scoreboard players remove @s rvn.preap 1
execute if score @s rvn.pguard matches 1.. run scoreboard players remove @s rvn.pguard 1
execute if score @s rvn.pguard matches 1.. if score #h rvn.tmp matches 0 run function rvn:pact/guard_sec
