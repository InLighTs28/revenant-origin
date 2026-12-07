# rvn:shell/press — touche Active 2 (sans s'accroupir). Deux usages selon la fenêtre.
execute if score @s rvn.shellt matches 1.. run return run function rvn:shell/release
execute if score @s rvn.shellcd matches 1.. run return run title @s actionbar {"translate":"rvn.msg.shell_cd","fallback":"The Shell is still mending.","color":"dark_gray"}
execute if score @s rvn.shell matches ..9 run return run title @s actionbar {"translate":"rvn.msg.shell_empty","fallback":"Not enough sighs stored. Strike first.","color":"dark_gray"}
function rvn:shell/raise
