# rvn:ascend/apply — recalcule le palier t = ⌊√rang⌋ et le bonus de vie du Revenant.
# Racine entière par simple montée : on cherche le plus grand t tel que (t+1)² > rang.
scoreboard players set @s rvn.asct 0
function rvn:ascend/sqrt
execute store result storage rvn:asc v int 1 run scoreboard players get @s rvn.asct
function rvn:ascend/hp with storage rvn:asc
