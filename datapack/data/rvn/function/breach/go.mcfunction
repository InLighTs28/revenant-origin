# rvn:breach/go {id, k} — vers le point mémorisé k<id> ; sinon, la sortie de secours de k.
$execute if data storage rvn:ret $(k)$(id).dim run return run function rvn:veil/tp with storage rvn:ret $(k)$(id)
$function rvn:breach/fallback_$(k)
