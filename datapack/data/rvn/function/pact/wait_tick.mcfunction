# rvn:pact/wait_tick — en tant que l'invocateur qui doit fixer le prix (60 s).
scoreboard players remove @s rvn.pactw 1
execute if score @s rvn.pactw matches ..0 run function rvn:pact/lapse
