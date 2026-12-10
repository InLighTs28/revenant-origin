# rvn:debug/dummy {hp} — un mannequin immobile de 100 PV max, à 3 blocs devant ; ses PV s'affichent en bas.
$execute positioned ^ ^ ^3 run summon minecraft:husk ~ ~ ~ {NoAI:1b,PersistenceRequired:1b,Silent:1b,Tags:["rvn.dummy"],attributes:[{id:"minecraft:generic.max_health",base:100d}],Health:$(hp)f,CustomName:'{"text":"Dummy","color":"gray"}',CustomNameVisible:1b}
