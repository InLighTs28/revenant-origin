# rvn:pact/ctr_died — le contractant est mort : son âme revient au Revenant.
scoreboard players set @s rvn.cdeath 0
tellraw @a[tag=rvn.bound_c] {"translate":"rvn.pact.died","fallback":"Your contractor is dead. Their soul was promised to you: +25.","color":"#6FECDE","italic":true}
tellraw @s {"translate":"rvn.pact.died_c","fallback":"The Pact ends with you. What was promised is taken.","color":"dark_gray","italic":true}
execute as @a[tag=rvn.bound_c] run function rvn:souls/gain {n:25}
function rvn:pact/end
