# rvn:origin/added — le pouvoir est (re)chargé : nouvelle origine OU reconnexion.
# On donne un identifiant unique au Revenant (sert à placer son domaine dans les Confins).
execute unless score @s rvn.id matches 1.. run function rvn:origin/new_id
scoreboard players add @s rvn.emp 0
scoreboard players add @s rvn.bank 0
scoreboard players add @s rvn.souls 0
execute unless score @s rvn.anchor matches 0.. run scoreboard players set @s rvn.anchor 2000
advancement grant @s only rvn:revenant/root
function rvn:call/forge_apply
function rvn:bound/id
scoreboard players add @s rvn.cinek 0
scoreboard players add @s rvn.asc 0
function rvn:ascend/apply
function rvn:name/ensure
