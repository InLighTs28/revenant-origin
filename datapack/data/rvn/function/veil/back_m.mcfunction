# rvn:veil/back_m {id} — macro en deux temps : on choisit la clé p<id>, puis on lit son contenu.
$execute unless data storage rvn:ret p$(id).dim run return run function rvn:veil/to_spawn
$function rvn:veil/tp with storage rvn:ret p$(id)
