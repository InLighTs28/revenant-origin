# rvn:awaken/turn — la mort le refuse : il devient Revenant (si la place est libre).
tag @s add rvn.awakening
execute store success score #ok rvn.tmp run origin set @s origins:origin rvn:revenant
execute if score #ok rvn.tmp matches 0 run return run function rvn:awaken/refused
function rvn:veil/to_domain
