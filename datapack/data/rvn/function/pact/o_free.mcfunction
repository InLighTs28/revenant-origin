tellraw @s {"translate": "rvn.pact.free_s", "fallback": "You tear the contract. It owes you nothing now.", "color": "gray", "italic": true}
tellraw @a[tag=rvn.bound_c] {"translate": "rvn.pact.free_r", "fallback": "Released. You leave with 20 souls.", "color": "#6FECDE"}
execute as @a[tag=rvn.bound_c] run function rvn:souls/gain {n:20}
function rvn:pact/end
