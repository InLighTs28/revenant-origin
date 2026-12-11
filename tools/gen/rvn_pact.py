# ===========================================================================
# 4 terdecies. Le Pacte : quand on appelle le Revenant par son vrai nom, il doit servir
# (exécuté DANS rvn_build.py, tout à la fin, après rvn_living.py)
# ===========================================================================
# 1. LE SCEAU — le Revenant répond au vrai nom et arrive au cercle. L'invocateur a 60 s pour fixer
#    le prix : 10 niveaux (le Pacte tient un jour, 20 min) ou son sang (−3 cœurs, 3 jours). Il reçoit
#    alors le Contrat scellé (un papier). Le Revenant y gagne 10 âmes. Sans prix, le cercle s'éteint.
# 2. LES ORDRES — le contractant ouvre le Pacte (s'accroupir le Contrat en main, ou cliquer) :
#      Viens      : le Revenant est arraché jusqu'à lui (5 s d'avertissement, 60 s de recharge).
#      Garde-moi  : 3 min. À moins de 24 blocs, l'un est protégé (Résistance), l'autre frappe fort (Force).
#                   S'il s'éloigne au-delà de 48 blocs, le Pacte le ronge (Ancrage −20/s).
#      Moissonne  : 3 min. Chaque âme qu'il prend donne de l'expérience au contractant.
#      Ordonne    : un ordre libre, dit dans le chat. Le Revenant le reçoit avec [Obéir] / [Se parjurer].
#      Libère-le  : fin du Pacte, le Revenant y gagne 20 âmes.
# 3. LA DÎME — chaque créature tuée par le contractant donne 1 âme au Revenant.
# 4. LA FIN — le temps s'écoule ; ou le contractant meurt (son âme revient au Revenant : +25) ;
#    ou le Revenant se parjure : il perd la moitié des âmes qu'il porte, Faiblesse II 5 min, et il ne
#    peut plus répondre à aucun appel pendant un jour. Le contractant retrouve ses cœurs.
# Un seul Pacte à la fois (il n'y a qu'un Revenant par monde) : rvn.bound_c (le Revenant),
# rvn.ctr (le contractant). rvn.pact = ticks restants (sur le Revenant).

def C(key, en, fr, color="gray", **kw):
    """Un morceau de texte traduit, avec son texte de secours, pour tellraw."""
    L(key, en, fr)
    d = {"translate": key, "fallback": en, "color": color}
    d.update(kw)
    return json.dumps(d, ensure_ascii=False)


def btn(key, en, fr, color, cmd_, hover_en, hover_fr):
    L(key + "_h", hover_en, hover_fr)
    return C(key, en, fr, color, clickEvent={"action": "run_command", "value": cmd_},
             hoverEvent={"action": "show_text", "contents": {"translate": key + "_h", "fallback": hover_en}})


def prepend(fn, text):
    p = os.path.join(DP, "data", NS, "function", fn + ".mcfunction")
    s = open(p, encoding="utf-8").read().split("\n")
    i = 0
    while i < len(s) and s[i].startswith("#"):
        i += 1
    s[i:i] = text.strip("\n").split("\n")
    open(p, "w", encoding="utf-8", newline="\n").write("\n".join(s))


HEAD = '{"text":"  ","color":"#2E8A8A"}'
BAR = '{"text":"────────────────────","color":"#24474A"}'

# --------------------------------------------------------------------- 1. le sceau
wfn("call/pact", f"""
    # rvn:call/pact — en tant que le Revenant, arrivé au cercle par son vrai nom. L'invocateur fixe le prix.
    tag @a remove rvn.ctr_wait
    tag @a[tag=rvn.caller] add rvn.ctr_wait
    scoreboard players set @a[tag=rvn.ctr_wait] rvn.pactw 1200
    scoreboard players enable @a[tag=rvn.ctr_wait] rvn.order
    tag @s add rvn.pact_wait
    tellraw @a[tag=rvn.ctr_wait] ["\\n",{BAR}]
    tellraw @a[tag=rvn.ctr_wait] [{HEAD},{C("rvn.pact.head", "THE PACT", "LE PACTE", "#6FECDE", bold=True)}]
    tellraw @a[tag=rvn.ctr_wait] [{HEAD},{C("rvn.pact.offer", "It came. It will serve you, for a price. Name it.", "Il est venu. Il te servira, contre un prix. Fixe-le.", "gray", italic=True)}]
    tellraw @a[tag=rvn.ctr_wait] ["  ",{btn("rvn.pact.p_lvl", "[10 levels · one day]", "[10 niveaux · un jour]", "#9FE8DE", "/trigger rvn.order set 11", "Pay 10 experience levels. The Pact holds for one day (20 minutes).", "Paie 10 niveaux d'expérience. Le Pacte tient un jour (20 minutes).")},"  ",{btn("rvn.pact.p_blood", "[Your blood · three days]", "[Ton sang · trois jours]", "#C0504D", "/trigger rvn.order set 12", "Lose 3 hearts while the Pact holds. It lasts three days (one hour).", "Perds 3 cœurs tant que le Pacte tient. Il dure trois jours (une heure).")}]
    tellraw @a[tag=rvn.ctr_wait] [{BAR}]
    title @s actionbar {C("rvn.pact.waiting", "Your caller is naming the price of the Pact...", "Ton invocateur fixe le prix du Pacte...", "#6FECDE")}
    tag @a remove rvn.caller
""")
wfn("pact/wait_tick", """
    # rvn:pact/wait_tick — en tant que l'invocateur qui doit fixer le prix (60 s).
    scoreboard players remove @s rvn.pactw 1
    execute if score @s rvn.pactw matches ..0 run function rvn:pact/lapse
""")
wfn("pact/lapse", f"""
    tag @s remove rvn.ctr_wait
    tellraw @s {C("rvn.pact.lapse", "You named no price. The circle goes cold.", "Tu n'as fixé aucun prix. Le cercle refroidit.", "dark_gray", italic=True)}
    tellraw @a[tag=rvn.pact_wait] {C("rvn.pact.lapse_r", "No price was named. You owe nothing.", "Aucun prix n'a été fixé. Tu ne dois rien.", "dark_gray")}
    tag @a remove rvn.pact_wait
""")
wfn("pact/pay_lvl", f"""
    execute unless entity @s[level=10..] run return run tellraw @s {C("rvn.pact.poor", "You do not have 10 levels to give.", "Tu n'as pas 10 niveaux à donner.", "dark_gray")}
    xp add @s -10 levels
    scoreboard players set #len rvn.tmp 24000
    function rvn:pact/seal
""")
wfn("pact/pay_blood", """
    attribute @s minecraft:generic.max_health modifier add rvn:pact -6 add_value
    tag @s add rvn.ctr_blood
    scoreboard players set #len rvn.tmp 72000
    function rvn:pact/seal
""")
L("rvn.item.contract", "Sealed Contract", "Contrat scellé")
L("rvn.item.contract_l", "Sneak with it in hand to give an order.", "Accroupis-toi en le tenant pour donner un ordre.")
wfn("pact/seal", f"""
    # rvn:pact/seal — en tant que le contractant : le prix est payé.
    tag @s remove rvn.ctr_wait
    tag @a remove rvn.ctr
    tag @s add rvn.ctr
    scoreboard players operation @a[tag=rvn.pact_wait] rvn.pact = #len rvn.tmp
    tag @a[tag=rvn.pact_wait] add rvn.bound_c
    tag @a remove rvn.pact_wait
    execute as @a[tag=rvn.bound_c] run function rvn:souls/gain {{n:10}}
    scoreboard players add @s rvn.ck 0
    scoreboard players operation @s rvn.ckl = @s rvn.ck
    scoreboard players set @s rvn.cdeath 0
    give @s minecraft:paper[minecraft:custom_data={{rvn_contract:1}},minecraft:item_name='{{"translate":"rvn.item.contract","fallback":"Sealed Contract","color":"#6FECDE"}}',minecraft:lore=['{{"translate":"rvn.item.contract_l","fallback":"Sneak with it in hand to give an order.","color":"gray","italic":false}}'],minecraft:enchantment_glint_override=true,minecraft:max_stack_size=1]
    playsound minecraft:block.end_portal_frame.fill player @a ~ ~ ~ 1 0.5
    particle minecraft:soul_fire_flame ~ ~1 ~ 0.6 0.8 0.6 0.04 40
    tellraw @s [{HEAD},{C("rvn.pact.sealed", "Sealed. It is yours to command.", "Scellé. Il est à tes ordres.", "#6FECDE", italic=True)}]
    function rvn:pact/menu
    execute as @a[tag=rvn.bound_c] run function rvn:pact/bound_msg
""")
wfn("pact/bound_msg", f"""
    tellraw @s ["\\n",{BAR}]
    tellraw @s [{HEAD},{C("rvn.pact.bound", "BOUND", "LIÉ", "#6FECDE", bold=True)}]
    tellraw @s [{HEAD},{C("rvn.pact.bound_d", "%s holds your contract. You come when called. You may defy them, but an oathbreaker pays.", "%s tient ton contrat. Tu viens quand on t'appelle. Tu peux désobéir, mais le parjure se paie.", "gray", **{"with": [{"selector": "@p[tag=rvn.ctr]", "color": "white"}]})}]
    tellraw @s [{HEAD},{C("rvn.pact.tithe", "Every life they take feeds you one soul.", "Chaque vie qu'il prend te nourrit d'une âme.", "dark_aqua")}]
    tellraw @s [{BAR}]
""")

# --------------------------------------------------------------------- 2. les ordres
wfn("pact/menu", f"""
    # rvn:pact/menu — en tant que le contractant.
    scoreboard players enable @s rvn.order
    tellraw @s ["\\n",{BAR}]
    tellraw @s [{HEAD},{C("rvn.pact.menu", "THE PACT · your orders", "LE PACTE · tes ordres", "#6FECDE", bold=True)}]
    tellraw @s ["  ",{btn("rvn.pact.o_come", "[Come]", "[Viens]", "#9FE8DE", "/trigger rvn.order set 1", "It is torn to your side, wherever it is. Once a minute.", "Il est arraché jusqu'à toi, où qu'il soit. Une fois par minute.")},"  ",{btn("rvn.pact.o_guard", "[Guard me]", "[Garde-moi]", "#9FE8DE", "/trigger rvn.order set 2", "3 minutes. Close to you, you are shielded and it strikes harder. Far away, the Pact gnaws at it.", "3 minutes. Près de toi, tu es protégé et il frappe plus fort. Loin, le Pacte le ronge.")},"  ",{btn("rvn.pact.o_reap", "[Reap for me]", "[Moissonne]", "#9FE8DE", "/trigger rvn.order set 3", "3 minutes. Every soul it takes gives you experience.", "3 minutes. Chaque âme qu'il prend te donne de l'expérience.")}]
    tellraw @s ["  ",{btn("rvn.pact.o_say", "[Command]", "[Ordonne]", "#E8E1CF", "/trigger rvn.order set 4", "Say what you want in chat. It must obey, or break the Pact.", "Dis ce que tu veux dans le chat. Il doit obéir, ou rompre le Pacte.")},"  ",{btn("rvn.pact.o_free", "[Release it]", "[Libère-le]", "dark_gray", "/trigger rvn.order set 5", "End the Pact. It leaves with 20 souls.", "Mettre fin au Pacte. Il part avec 20 âmes.")}]
    tellraw @s [{BAR}]
""")
wfn("pact/order", f"""
    # rvn:pact/order — en tant qu'un joueur qui a cliqué (rvn.order).
    execute if entity @s[tag=rvn.ctr_wait] if score @s rvn.order matches 11 run function rvn:pact/pay_lvl
    execute if entity @s[tag=rvn.ctr_wait] if score @s rvn.order matches 12 run function rvn:pact/pay_blood
    execute if entity @s[tag=rvn.ctr] unless entity @a[tag=rvn.bound_c] if score @s rvn.order matches 1..5 run tellraw @s {C("rvn.pact.away", "It is beyond your reach right now.", "Il est hors de ta portée pour l'instant.", "dark_gray")}
    execute if entity @s[tag=rvn.ctr] if entity @a[tag=rvn.bound_c] if score @s rvn.order matches 1 run function rvn:pact/o_come
    execute if entity @s[tag=rvn.ctr] if entity @a[tag=rvn.bound_c] if score @s rvn.order matches 2 run function rvn:pact/o_guard
    execute if entity @s[tag=rvn.ctr] if entity @a[tag=rvn.bound_c] if score @s rvn.order matches 3 run function rvn:pact/o_reap
    execute if entity @s[tag=rvn.ctr] if entity @a[tag=rvn.bound_c] if score @s rvn.order matches 4 run function rvn:pact/o_say
    execute if entity @s[tag=rvn.ctr] if entity @a[tag=rvn.bound_c] if score @s rvn.order matches 5 run function rvn:pact/o_free
    scoreboard players set @s rvn.order 0
    scoreboard players enable @s rvn.order
""")
wfn("pact/o_come", f"""
    execute if score #pcome rvn.tmp matches 1.. run return run tellraw @s {C("rvn.pact.come_cd", "It is still recovering from the last summons.", "Il se remet encore du dernier appel.", "dark_gray")}
    scoreboard players set #pcome rvn.tmp 1200
    tellraw @s {C("rvn.pact.come_s", "You pull on the contract. It is coming.", "Tu tires sur le contrat. Il arrive.", "#9FE8DE", italic=True)}
    execute as @a[tag=rvn.bound_c] run scoreboard players set @s rvn.pcome 100
    title @a[tag=rvn.bound_c] times 5 60 10
    title @a[tag=rvn.bound_c] title ""
    title @a[tag=rvn.bound_c] subtitle {C("rvn.pact.come_r", "Your contractor calls. You will be taken in 5 seconds.", "Ton contractant t'appelle. Tu seras emporté dans 5 secondes.", "#6FECDE")}
    execute as @a[tag=rvn.bound_c] at @s run playsound minecraft:block.chain.break player @s ~ ~ ~ 1 0.5
""")
wfn("pact/come_go", """
    # rvn:pact/come_go — en tant que le Revenant : arraché jusqu'au contractant.
    execute unless entity @a[tag=rvn.ctr] run return 0
    execute unless dimension rvn:ashen_reach store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
    execute unless dimension rvn:ashen_reach run function rvn:veil/save with storage rvn:tmp id
    scoreboard players set @s rvn.reform 0
    tag @s remove rvn.at_altar
    tp @s @p[tag=rvn.ctr]
    execute at @s run function rvn:bound/here
    scoreboard players set @s rvn.cinek 3
    scoreboard players set @s rvn.cine 0
    execute at @s run playsound minecraft:entity.warden.emerge player @a ~ ~ ~ 1 1.1
""")
wfn("pact/o_guard", f"""
    execute as @a[tag=rvn.bound_c] run scoreboard players set @s rvn.pguard 3600
    tellraw @s {C("rvn.pact.guard_s", "It must stay at your side for three minutes.", "Il doit rester à tes côtés trois minutes.", "#9FE8DE", italic=True)}
    title @a[tag=rvn.bound_c] actionbar {C("rvn.pact.guard_r", "ORDER: guard your contractor (3 min). Stay close.", "ORDRE : garder ton contractant (3 min). Reste près de lui.", "#6FECDE")}
""")
wfn("pact/o_reap", f"""
    execute as @a[tag=rvn.bound_c] run scoreboard players set @s rvn.preap 3600
    tellraw @s {C("rvn.pact.reap_s", "Every soul it takes for three minutes is partly yours.", "Pendant trois minutes, chaque âme qu'il prend est un peu à toi.", "#9FE8DE", italic=True)}
    title @a[tag=rvn.bound_c] actionbar {C("rvn.pact.reap_r", "ORDER: reap for your contractor (3 min).", "ORDRE : moissonner pour ton contractant (3 min).", "#6FECDE")}
""")
wfn("pact/o_say", f"""
    tellraw @s {C("rvn.pact.say_s", "Speak your order in chat. It has been told to listen.", "Dis ton ordre dans le chat. Il a reçu l'ordre d'écouter.", "#9FE8DE", italic=True)}
    scoreboard players enable @a[tag=rvn.bound_c] rvn.menu
    tellraw @a[tag=rvn.bound_c] ["\\n",{HEAD},{C("rvn.pact.say_r", "%s gives you an order. Read the chat.", "%s te donne un ordre. Lis le chat.", "#6FECDE", bold=True, **{"with": [{"selector": "@p[tag=rvn.ctr]", "color": "white"}]})}]
    tellraw @a[tag=rvn.bound_c] ["  ",{btn("rvn.pact.obey", "[Obey]", "[Obéir]", "#9FE8DE", "/trigger rvn.menu set 81", "Do what was asked. The Pact holds.", "Faire ce qui est demandé. Le Pacte tient.")},"  ",{btn("rvn.pact.defy", "[Break the Pact]", "[Se parjurer]", "#C0504D", "/trigger rvn.menu set 82", "Refuse. You lose half the souls you carry, are weakened for 5 minutes and cannot answer any call for a day.", "Refuser. Tu perds la moitié des âmes que tu portes, tu es affaibli 5 minutes et tu ne peux répondre à aucun appel pendant un jour.")}]
""")
wfn("pact/o_free", f"""
    tellraw @s {C("rvn.pact.free_s", "You tear the contract. It owes you nothing now.", "Tu déchires le contrat. Il ne te doit plus rien.", "gray", italic=True)}
    tellraw @a[tag=rvn.bound_c] {C("rvn.pact.free_r", "Released. You leave with 20 souls.", "Libéré. Tu pars avec 20 âmes.", "#6FECDE")}
    execute as @a[tag=rvn.bound_c] run function rvn:souls/gain {{n:20}}
    function rvn:pact/end
""")
wfn("pact/answer", f"""
    # rvn:pact/answer — en tant que le Revenant ; rvn.menu = 81 (obéir) ou 82 (se parjurer).
    execute unless entity @s[tag=rvn.bound_c] run return run scoreboard players set @s rvn.menu 0
    execute if score @s rvn.menu matches 81 run tellraw @a[tag=rvn.ctr] {C("rvn.pact.obeyed", "It bows its head. It will obey.", "Il baisse la tête. Il obéira.", "#9FE8DE", italic=True)}
    execute if score @s rvn.menu matches 81 run tellraw @s {C("rvn.pact.obeyed_r", "You bow to the contract.", "Tu t'inclines devant le contrat.", "gray")}
    execute if score @s rvn.menu matches 82 run function rvn:pact/forswear
    scoreboard players set @s rvn.menu 0
""")
wfn("pact/forswear", f"""
    # rvn:pact/forswear — en tant que le Revenant : il rompt le Pacte.
    scoreboard players operation #h rvn.tmp = @s rvn.souls
    scoreboard players set #two rvn.tmp 2
    scoreboard players operation #h rvn.tmp /= #two rvn.tmp
    scoreboard players operation @s rvn.souls -= #h rvn.tmp
    effect give @s minecraft:weakness 300 1
    scoreboard players set @s rvn.forsw 24000
    playsound minecraft:entity.wither.break_block player @a ~ ~ ~ 0.6 0.6
    tellraw @s {C("rvn.pact.forsworn", "Oathbreaker. Half your souls tear away. No call will reach you for a day.", "Parjure. La moitié de tes âmes s'arrache. Aucun appel ne t'atteindra pendant un jour.", "dark_red", italic=True)}
    tellraw @a[tag=rvn.ctr] {C("rvn.pact.forsworn_c", "It broke the Pact. The contract crumbles to ash, and your price returns to you.", "Il a rompu le Pacte. Le contrat tombe en cendres, et ton prix te revient.", "dark_red", italic=True)}
    execute as @a[tag=rvn.ctr,tag=!rvn.ctr_blood] run xp add @s 10 levels
    function rvn:pact/end
""")
wfn("pact/end", f"""
    # rvn:pact/end — fin du Pacte, quelle qu'en soit la raison.
    execute as @a[tag=rvn.ctr_blood] run attribute @s minecraft:generic.max_health modifier remove rvn:pact
    tag @a remove rvn.ctr_blood
    clear @a[tag=rvn.ctr] minecraft:paper[minecraft:custom_data={{rvn_contract:1}}]
    scoreboard players set @a[tag=rvn.bound_c] rvn.pact 0
    scoreboard players set @a[tag=rvn.bound_c] rvn.pguard 0
    scoreboard players set @a[tag=rvn.bound_c] rvn.preap 0
    scoreboard players set @a[tag=rvn.bound_c] rvn.pcome 0
    scoreboard players set #pcome rvn.tmp 0
    tag @a remove rvn.ctr
    tag @a remove rvn.bound_c
""")
L("rvn.pact.expired", "The Pact has run its course. You are your own again.", "Le Pacte a fait son temps. Tu t'appartiens de nouveau.")
L("rvn.pact.expired_c", "The contract fades in your hands. The Pact is over.", "Le contrat s'efface entre tes mains. Le Pacte est terminé.")
L("rvn.pact.died", "Your contractor is dead. Their soul was promised to you: +25.", "Ton contractant est mort. Son âme t'était promise : +25.")
L("rvn.pact.died_c", "The Pact ends with you. What was promised is taken.", "Le Pacte finit avec toi. Ce qui était promis est pris.")

# --------------------------------------------------------------------- 3. le tick
wfn("pact/bound_tick", f"""
    # rvn:pact/bound_tick — en tant que le Revenant lié, chaque tick.
    scoreboard players remove @s rvn.pact 1
    execute if score @s rvn.pact matches ..0 run tellraw @s {{"translate":"rvn.pact.expired","fallback":"The Pact has run its course. You are your own again.","color":"#6FECDE","italic":true}}
    execute if score @s rvn.pact matches ..0 run tellraw @a[tag=rvn.ctr] {{"translate":"rvn.pact.expired_c","fallback":"The contract fades in your hands. The Pact is over.","color":"gray","italic":true}}
    execute if score @s rvn.pact matches ..0 run return run function rvn:pact/end
    execute if score @s rvn.pcome matches 1.. run scoreboard players remove @s rvn.pcome 1
    execute if score @s rvn.pcome matches 1 run function rvn:pact/come_go
    execute if score @s rvn.preap matches 1.. run scoreboard players remove @s rvn.preap 1
    execute if score @s rvn.pguard matches 1.. run scoreboard players remove @s rvn.pguard 1
    execute if score @s rvn.pguard matches 1.. if score #h rvn.tmp matches 0 run function rvn:pact/guard_sec
""")
wfn("pact/guard_sec", f"""
    # rvn:pact/guard_sec — chaque seconde de « Garde-moi ».
    tag @s add rvn.me
    execute at @s if entity @a[tag=rvn.ctr,distance=..24] run effect give @a[tag=rvn.ctr] minecraft:resistance 2 0 true
    execute at @s if entity @a[tag=rvn.ctr,distance=..24] run effect give @s minecraft:strength 2 0 true
    execute at @s unless entity @a[tag=rvn.ctr,distance=..48] run scoreboard players remove @s rvn.anchor 20
    execute at @s unless entity @a[tag=rvn.ctr,distance=..48] run title @s actionbar {C("rvn.pact.gnaw", "The Pact gnaws at you. Go back to your contractor.", "Le Pacte te ronge. Retourne auprès de ton contractant.", "dark_red")}
    tag @s remove rvn.me
""")
wfn("pact/ctr_tick", """
    # rvn:pact/ctr_tick — en tant que le contractant, chaque tick : la dîme, le menu au Contrat.
    execute if score @s rvn.ck > @s rvn.ckl as @a[tag=rvn.bound_c] run function rvn:souls/gain {n:1}
    scoreboard players operation @s rvn.ckl = @s rvn.ck
    execute if predicate rvn:sneaking unless entity @s[tag=rvn.sneak_was] if items entity @s weapon.mainhand minecraft:paper[minecraft:custom_data~{rvn_contract:1}] run function rvn:pact/menu
    tag @s remove rvn.sneak_was
    execute if predicate rvn:sneaking run tag @s add rvn.sneak_was
""")
wfn("pact/ctr_died", f"""
    # rvn:pact/ctr_died — le contractant est mort : son âme revient au Revenant.
    scoreboard players set @s rvn.cdeath 0
    tellraw @a[tag=rvn.bound_c] {{"translate":"rvn.pact.died","fallback":"Your contractor is dead. Their soul was promised to you: +25.","color":"#6FECDE","italic":true}}
    tellraw @s {{"translate":"rvn.pact.died_c","fallback":"The Pact ends with you. What was promised is taken.","color":"dark_gray","italic":true}}
    execute as @a[tag=rvn.bound_c] run function rvn:souls/gain {{n:25}}
    function rvn:pact/end
""")

# --------------------------------------------------------------------- branchements
hook("load", "\n".join(["scoreboard objectives add rvn.order trigger", "scoreboard objectives add rvn.pact dummy",
                        "scoreboard objectives add rvn.pactw dummy", "scoreboard objectives add rvn.pguard dummy",
                        "scoreboard objectives add rvn.preap dummy", "scoreboard objectives add rvn.pcome dummy",
                        "scoreboard objectives add rvn.forsw dummy", "scoreboard objectives add rvn.ckl dummy",
                        "scoreboard objectives add rvn.ck minecraft.custom:minecraft.mob_kills",
                        "scoreboard objectives add rvn.cdeath deathCount"]))
hook("tick", "\n".join([
    "# Le Pacte : l'invocateur qui fixe le prix, le contractant, et les clics sur les ordres.",
    "execute as @a[tag=rvn.ctr_wait] run function rvn:pact/wait_tick",
    "execute as @a[scores={rvn.order=1..}] run function rvn:pact/order",
    "execute as @a[tag=rvn.ctr,scores={rvn.cdeath=1..}] run function rvn:pact/ctr_died",
    "execute as @a[tag=rvn.ctr] run function rvn:pact/ctr_tick",
    "execute if score #pcome rvn.tmp matches 1.. run scoreboard players remove #pcome rvn.tmp 1",
]))
hook("tick/player", "\n".join([
    "execute if entity @s[tag=rvn.bound_c] run function rvn:pact/bound_tick",
    "execute if score @s rvn.forsw matches 1.. run scoreboard players remove @s rvn.forsw 1",
]))
# le parjure n'entend plus les appels ; les boutons 81-82
prepend("altar/click", "execute if score @s rvn.menu matches 81..82 run return run function rvn:pact/answer")
prepend("call/ring", f"execute if score @s rvn.forsw matches 1.. run return run scoreboard players set @s rvn.call 0")
prepend("call/item", "execute if data entity @s Item.components.\"minecraft:custom_data\".rvn_contract run return 0")
# « Moissonne » : chaque âme prise donne 4 points d'expérience au contractant
hook("souls/gain", "execute if score @s rvn.preap matches 1.. run xp add @a[tag=rvn.ctr] 4 points")
_rp = os.path.join(DP, "data", NS, "function", "call", "ring.mcfunction")
_r = open(_rp, encoding="utf-8").read().replace("The pact will bind you both.", "If you answer, you will be bound to serve them.")
open(_rp, "w", encoding="utf-8", newline="\n").write(_r)
# le Revenant qui quitte l'origine rompt le Pacte sans pénalité
hook("origin/lost", "execute if entity @s[tag=rvn.bound_c] run function rvn:pact/end")

# l'Appel réussi ne donne plus la force d'un coup : il ouvre le Pacte (ancien texte gardé pour la Sorcière)
L("rvn.call.true", "%s speaks your true name. If you answer, you will be bound to serve them.",
  "%s prononce ton vrai nom. Si tu réponds, tu seras lié et tu devras le servir.")
hook("debug", 'tellraw @s ["",{"text":"Pact ","color":"#E8E1CF"},{"text":"[Seal with me]","color":"dark_aqua","clickEvent":{"action":"run_command","value":"/function rvn:debug/pact"}}," ",{"text":"[Orders]","color":"gray","clickEvent":{"action":"run_command","value":"/function rvn:pact/menu"}}," ",{"text":"[End]","color":"dark_gray","clickEvent":{"action":"run_command","value":"/function rvn:pact/end"}}]')
wfn("debug/pact", """
    # rvn:debug/pact — seul pour tester : on est à la fois le Revenant lié et le contractant.
    tag @s add rvn.pact_wait
    scoreboard players set #len rvn.tmp 24000
    xp add @s 10 levels
    function rvn:pact/seal
""")
