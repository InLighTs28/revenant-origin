# rvn:domain/build_m {x, w} — l'Autel (le premier ouvrage) aplanit d'abord sa clairière.
$execute if data storage rvn:tmp dom{w:"altar"} in rvn:ashen_reach positioned $(x) 34 0 run function rvn:domain/clear
$execute in rvn:ashen_reach positioned $(x) 34 0 run function rvn:domain/w/$(w)
