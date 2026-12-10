# rvn:hud/sync — copie les scores dans les ressources Apoli (les jauges visibles).
# Les scores restent la vérité ; les ressources ne servent qu'à l'affichage.
scoreboard players operation #a rvn.tmp = @s rvn.anchor
scoreboard players operation #a rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:anchor = #a rvn.tmp
apoli:resource operation @s rvn:souls_bar = @s rvn.souls
apoli:resource operation @s rvn:dark_tide_bar = @s rvn.tide
scoreboard players set #100 rvn.tmp 100
apoli:resource operation @s rvn:hud_cap = @s rvn.cap
apoli:resource operation @s rvn:hud_emp = @s rvn.emp
apoli:resource operation @s rvn:hud_ves = @s rvn.vessel
apoli:resource operation @s rvn:hud_asc = @s rvn.asc
scoreboard players operation #p rvn.tmp = @s rvn.cd1
scoreboard players operation #p rvn.tmp *= #100 rvn.tmp
execute if score @s rvn.cm1 matches 1.. run scoreboard players operation #p rvn.tmp /= @s rvn.cm1
apoli:resource operation @s rvn:hud_c1 = #p rvn.tmp
scoreboard players operation #p rvn.tmp = @s rvn.cd2
scoreboard players operation #p rvn.tmp *= #100 rvn.tmp
execute if score @s rvn.cm2 matches 1.. run scoreboard players operation #p rvn.tmp /= @s rvn.cm2
apoli:resource operation @s rvn:hud_c2 = #p rvn.tmp
scoreboard players operation #p rvn.tmp = @s rvn.cd3
scoreboard players operation #p rvn.tmp *= #100 rvn.tmp
execute if score @s rvn.cm3 matches 1.. run scoreboard players operation #p rvn.tmp /= @s rvn.cm3
apoli:resource operation @s rvn:hud_c3 = #p rvn.tmp
scoreboard players operation #p rvn.tmp = @s rvn.cd4
scoreboard players operation #p rvn.tmp *= #100 rvn.tmp
execute if score @s rvn.cm4 matches 1.. run scoreboard players operation #p rvn.tmp /= @s rvn.cm4
apoli:resource operation @s rvn:hud_c4 = #p rvn.tmp
scoreboard players set #o rvn.tmp 0
execute if entity @s[tag=rvn.c_iron] run scoreboard players set #o rvn.tmp 1
execute if entity @s[tag=rvn.c_shadow] run scoreboard players set #o rvn.tmp 2
execute if entity @s[tag=rvn.c_veil] run scoreboard players set #o rvn.tmp 3
execute if entity @s[tag=rvn.c_vigil] run scoreboard players set #o rvn.tmp 4
execute if entity @s[tag=rvn.c_shroud] run scoreboard players set #o rvn.tmp 5
apoli:resource operation @s rvn:hud_oath = #o rvn.tmp
execute store success score #o rvn.tmp if entity @e[type=minecraft:marker,tag=rvn.echo,distance=..6]
apoli:resource operation @s rvn:hud_echo = #o rvn.tmp
scoreboard players set #o rvn.tmp 0
scoreboard players operation #me rvn.tmp = @s rvn.id
execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run scoreboard players add #o rvn.tmp 1
execute if score #o rvn.tmp matches 5.. run scoreboard players set #o rvn.tmp 4
apoli:resource operation @s rvn:hud_leg = #o rvn.tmp
scoreboard players set #20 rvn.tmp 20
scoreboard players operation #o rvn.tmp = @s rvn.cd1
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_s1 = #o rvn.tmp
scoreboard players operation #o rvn.tmp = @s rvn.cd2
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_s2 = #o rvn.tmp
scoreboard players operation #o rvn.tmp = @s rvn.cd3
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_s3 = #o rvn.tmp
scoreboard players operation #o rvn.tmp = @s rvn.cd4
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_s4 = #o rvn.tmp
scoreboard players operation #o rvn.tmp = @s rvn.meld
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_tmeld = #o rvn.tmp
scoreboard players operation #o rvn.tmp = @s rvn.shellt
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_tshell = #o rvn.tmp
scoreboard players operation #o rvn.tmp = @s rvn.jcd
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_tjudg = #o rvn.tmp
scoreboard players set #t rvn.tmp 0
execute if score @s rvn.tide matches 1.. run scoreboard players operation #t rvn.tmp = @s rvn.tidet
scoreboard players operation #o rvn.tmp = #t rvn.tmp
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_ttide = #o rvn.tmp
scoreboard players set #t rvn.tmp 0
execute store result score #t rvn.tmp run scoreboard players get @e[type=minecraft:marker,tag=rvn.echo,distance=..6,sort=nearest,limit=1] rvn.et
scoreboard players operation #o rvn.tmp = #t rvn.tmp
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_techo = #o rvn.tmp
scoreboard players operation #o rvn.tmp = @s rvn.reform
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_treform = #o rvn.tmp
scoreboard players operation #o rvn.tmp = @s rvn.callt
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_tcall = #o rvn.tmp
scoreboard players operation #o rvn.tmp = @s rvn.forft
execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19
scoreboard players add #o rvn.tmp 19
scoreboard players operation #o rvn.tmp /= #20 rvn.tmp
apoli:resource operation @s rvn:hud_tforft = #o rvn.tmp
