$data modify storage rvn:tmp br.k set from storage rvn:ret a$(id).k
$data modify storage rvn:tmp br.id set value $(id)
function rvn:breach/go with storage rvn:tmp br
playsound minecraft:particle.soul_escape player @a ~ ~ ~ 1 0.5
