# rvn:load — crée les scores. Lancée au chargement du monde (#minecraft:load).
# Convention de nommage : rvn.<chose>. Les « faux joueurs » commencent par # (#next, #n...).
scoreboard objectives add rvn.id dummy
scoreboard objectives add rvn.vessel dummy
scoreboard objectives add rvn.vprev dummy
scoreboard objectives add rvn.anchor dummy
scoreboard objectives add rvn.souls dummy
scoreboard objectives add rvn.bank dummy
scoreboard objectives add rvn.emp dummy
scoreboard objectives add rvn.cap dummy
scoreboard objectives add rvn.tide dummy
scoreboard objectives add rvn.tidet dummy
scoreboard objectives add rvn.shell dummy
scoreboard objectives add rvn.shellt dummy
scoreboard objectives add rvn.shellcd dummy
scoreboard objectives add rvn.jt dummy
scoreboard objectives add rvn.jcd dummy
scoreboard objectives add rvn.jsrc dummy
scoreboard objectives add rvn.rtick dummy
scoreboard objectives add rvn.throne dummy
scoreboard objectives add rvn.name dummy
scoreboard objectives add rvn.menu trigger
scoreboard objectives add rvn.tmp dummy
scoreboard players add #next rvn.id 0
scoreboard players set #one rvn.tmp 1
scoreboard objectives add rvn.reap dummy
scoreboard objectives add rvn.sppend dummy
scoreboard objectives add rvn.eown dummy
scoreboard objectives add rvn.ecls dummy
scoreboard objectives add rvn.et dummy
scoreboard objectives add rvn.etry dummy
scoreboard objectives add rvn.o1 dummy
scoreboard objectives add rvn.o2 dummy
scoreboard objectives add rvn.o3 dummy
scoreboard objectives add rvn.q1 dummy
scoreboard objectives add rvn.q2 dummy
scoreboard objectives add rvn.q3 dummy
scoreboard objectives add rvn.q4 dummy
scoreboard objectives add rvn.q5 dummy
scoreboard objectives add rvn.q6 dummy
scoreboard objectives add rvn.q7 dummy
scoreboard objectives add rvn.world dummy
# Serments (rvn_oath.py)
scoreboard objectives add rvn.respec dummy
scoreboard objectives add rvn.mk minecraft.custom:minecraft.mob_kills
scoreboard objectives add rvn.hp dummy
scoreboard objectives add rvn.rpcd dummy
scoreboard players set #2 rvn.tmp 2
scoreboard players set #20 rvn.tmp 20
scoreboard players set #40 rvn.tmp 40
scoreboard objectives add rvn.meld dummy
scoreboard objectives add rvn.reform dummy
scoreboard objectives add rvn.undone dummy
scoreboard objectives add rvn.call dummy
scoreboard objectives add rvn.callt dummy
scoreboard objectives add rvn.forft dummy
scoreboard objectives add rvn.forge dummy
scoreboard objectives add rvn.dimc dummy
scoreboard objectives add rvn.npct dummy
scoreboard objectives add rvn.npck dummy
scoreboard objectives add rvn.npcf dummy
scoreboard objectives add rvn.cine dummy
scoreboard objectives add rvn.cinek dummy
scoreboard objectives add rvn.fate dummy
scoreboard objectives add rvn.cd1 dummy
scoreboard objectives add rvn.cm1 dummy
scoreboard objectives add rvn.cd2 dummy
scoreboard objectives add rvn.cm2 dummy
scoreboard objectives add rvn.cd3 dummy
scoreboard objectives add rvn.cm3 dummy
scoreboard objectives add rvn.cd4 dummy
scoreboard objectives add rvn.cm4 dummy
scoreboard objectives add rvn.asc dummy
scoreboard objectives add rvn.asct dummy
scoreboard objectives add rvn.sight dummy
scoreboard objectives add rvn.uok dummy
scoreboard objectives add rvn.ust dummy
scoreboard objectives add rvn.wt dummy
scoreboard objectives add rvn.order trigger
scoreboard objectives add rvn.pact dummy
scoreboard objectives add rvn.pactw dummy
scoreboard objectives add rvn.pguard dummy
scoreboard objectives add rvn.preap dummy
scoreboard objectives add rvn.pcome dummy
scoreboard objectives add rvn.forsw dummy
scoreboard objectives add rvn.ckl dummy
scoreboard objectives add rvn.ck minecraft.custom:minecraft.mob_kills
scoreboard objectives add rvn.cdeath deathCount
