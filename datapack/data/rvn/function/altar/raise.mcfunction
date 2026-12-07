# rvn:altar/raise — paie le palier suivant avec les âmes déposées.
# « return run » arrête la fonction dès qu'une ligne a réussi (sinon on monterait de 2 paliers).
execute if score @s rvn.emp matches 5.. run return run tellraw @s {"translate":"rvn.msg.max","fallback":"Your Dominion is absolute.","color":"gold"}
execute if score @s rvn.emp matches 0 if score @s rvn.bank matches 30.. run return run function rvn:altar/raise_do {cost:30}
execute if score @s rvn.emp matches 1 if score @s rvn.bank matches 100.. run return run function rvn:altar/raise_do {cost:100}
execute if score @s rvn.emp matches 2 if score @s rvn.bank matches 250.. run return run function rvn:altar/raise_do {cost:250}
execute if score @s rvn.emp matches 3 if score @s rvn.bank matches 600.. run return run function rvn:altar/raise_do {cost:600}
execute if score @s rvn.emp matches 4 if score @s rvn.bank matches 1200.. run return run function rvn:altar/raise_do {cost:1200}
tellraw @s {"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}
