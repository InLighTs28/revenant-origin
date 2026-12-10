# rvn:ascend/hp {v} — +v points de vie max (remplace l'ancien bonus : un seul modificateur rvn:ascension).
attribute @s minecraft:generic.max_health modifier remove rvn:ascension
$attribute @s minecraft:generic.max_health modifier add rvn:ascension $(v) add_value
