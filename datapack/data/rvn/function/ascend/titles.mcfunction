# rvn:ascend/titles — un titre aux rangs ronds (cosmétique).
execute if score @s rvn.asc matches 10 run tellraw @a [{"selector":"@s","color":"gray"},{"text":" · ","color":"dark_gray"},{"translate":"rvn.asc.t10","fallback":"Ascendant","color":"aqua","italic":true}]
execute if score @s rvn.asc matches 25 run tellraw @a [{"selector":"@s","color":"gray"},{"text":" · ","color":"dark_gray"},{"translate":"rvn.asc.t25","fallback":"Hollow Saint","color":"aqua","italic":true}]
execute if score @s rvn.asc matches 50 run tellraw @a [{"selector":"@s","color":"gray"},{"text":" · ","color":"dark_gray"},{"translate":"rvn.asc.t50","fallback":"The Unending","color":"aqua","italic":true}]
execute if score @s rvn.asc matches 100 run tellraw @a [{"selector":"@s","color":"gray"},{"text":" · ","color":"dark_gray"},{"translate":"rvn.asc.t100","fallback":"Throne Beyond Death","color":"aqua","italic":true}]
execute if score @s rvn.asc matches 250 run tellraw @a [{"selector":"@s","color":"gray"},{"text":" · ","color":"dark_gray"},{"translate":"rvn.asc.t250","fallback":"What the Veil Fears","color":"aqua","italic":true}]
