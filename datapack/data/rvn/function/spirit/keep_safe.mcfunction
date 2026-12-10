# rvn:spirit/keep_safe {id} — le retour pointe sur le dernier sol sûr, s'il y en a un.
$execute if data storage rvn:ret g$(id).dim run data modify storage rvn:ret p$(id) set from storage rvn:ret g$(id)
