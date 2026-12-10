# rvn:debug/call {k} — 1 = un appel par ton vrai nom, 2 = par un faux nom.
kill @e[type=minecraft:marker,tag=rvn.circle]
execute positioned ^ ^ ^5 run summon minecraft:marker ~ ~ ~ {Tags:["rvn.circle"]}
$function rvn:call/ring {k:$(k)}
