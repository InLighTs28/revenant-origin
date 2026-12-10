# ===========================================================================
# 4 quater. Avancements (la progression racontée) et menu de debug (exécuté DANS rvn_build.py)
# ===========================================================================
# Technique : chaque avancement a un seul critère « minecraft:impossible » : le jeu ne le donne
# jamais tout seul. Ce sont NOS fonctions qui l'accordent (advancement grant) au bon moment.
# Pour ne pas éparpiller ces lignes, hook() les AJOUTE à la fin des fonctions déjà écrites.


def hook(fn, line):
    p = os.path.join(DP, "data", NS, "function", fn + ".mcfunction")
    with open(p, "a", encoding="utf-8", newline="\n") as f:
        f.write(line.rstrip("\n") + "\n")


def grant(a):
    return f"advancement grant @s only {NS}:revenant/{a}"


ADV = [
    # id, parent, icône, cadre, EN titre, EN texte, FR titre, FR texte
    ("root", None, "iron_chestplate", "task",
     "The Ironbound", "The flesh let go. The soul did not.",
     "L'Enchâssé", "La chair a lâché prise. L'âme, non."),
    ("shade", "root", "phantom_membrane", "task",
     "Hollow", "Take off every piece of iron and see what is left of you.",
     "Creux", "Retire tout ton fer et vois ce qu'il reste de toi."),
    ("fortress", "root", "netherite_chestplate", "goal",
     "Walking Fortress", "Wear four pieces of metal. Become a wall.",
     "Forteresse en marche", "Porte quatre pièces de métal. Deviens un rempart."),
    ("first_soul", "root", "echo_shard", "task",
     "First Breath", "Tear a soul from a living thing and drink it.",
     "Premier souffle", "Arrache une âme à un vivant et bois-la."),
    ("crossing", "first_soul", "ender_eye", "task",
     "Beyond the Veil", "Cross into the Ashen Reach, the grey land that has been waiting for you.",
     "Par-delà le voile", "Passe dans les Confins Cendrés, la terre grise qui t'attendait."),
    ("bank", "crossing", "soul_lantern", "task",
     "The First Offering", "Lay your souls on the Altar. What is given there is never lost.",
     "La première offrande", "Dépose tes âmes sur l'Autel. Ce qu'on y donne ne se perd jamais."),
    ("dom1", "bank", "chain", "task",
     "Dominion I · A Name", "The realm beyond the veil learns your name.",
     "Emprise I · Un nom", "Le royaume d'au-delà du voile apprend ton nom."),
    ("dom2", "dom1", "goat_horn", "goal",
     "Dominion II · The Threshold", "Five oaths wait beyond the Threshold. Press K.",
     "Emprise II · Le Seuil", "Cinq serments attendent au-delà du Seuil. Touche K."),
    ("oath_iron", "dom2", "netherite_chestplate", "goal",
     "Oath of Iron", "You swore to become the fortress.",
     "Serment du Fer", "Tu as juré de devenir la forteresse."),
    ("oath_shadow", "dom2", "bone", "goal",
     "Oath of Shadows", "You swore that the dead would march again.",
     "Serment des Ombres", "Tu as juré que les morts marcheraient encore."),
    ("oath_veil", "dom2", "ender_pearl", "goal",
     "Oath of the Veil", "You swore that no wall of this world would hold you.",
     "Serment du Voile", "Tu as juré qu'aucun mur de ce monde ne te retiendrait."),
    ("oath_vigil", "dom2", "totem_of_undying", "goal",
     "Oath of the Vigil", "You swore to keep the living from your own fate.",
     "Serment de la Veille", "Tu as juré de garder les vivants de ton propre sort."),
    ("oath_shroud", "dom2", "ink_sac", "goal",
     "Oath of the Shroud", "You swore that the dark would have your face.",
     "Serment du Linceul", "Tu as juré que le noir porterait ton visage."),
    ("dom3", "dom2", "lodestone", "task",
     "Dominion III · The Court of Ash", "Your realm has walls now, and walls keep echoes.",
     "Emprise III · La cour de cendre", "Ton royaume a des murs, et les murs gardent les échos."),
    ("dom4", "dom3", "netherite_upgrade_smithing_template", "task",
     "Dominion IV · Iron That Remembers", "Your armor begins to remember the souls it held.",
     "Emprise IV · Le fer qui se souvient", "Ton armure commence à se souvenir des âmes qu'elle a tenues."),
    ("dom5", "dom4", "nether_star", "challenge",
     "Dominion V · Last Reign", "Nothing in this world is yours. Everything beyond it is.",
     "Emprise V · Dernier règne", "Rien en ce monde n'est à toi. Tout ce qui est au-delà l'est."),
    ("arise", "first_soul", "bone", "task",
     "Rise", "Raise your first shadow from an echo.",
     "Relève-toi", "Lève ta première ombre depuis un écho."),
    ("legend", "arise", "dragon_head", "challenge",
     "Crown of the Dead", "Raise a legendary shadow. There will never be another in this world.",
     "Couronne des morts", "Lève une ombre légendaire. Il n'y en aura jamais d'autre en ce monde."),
    ("judgment", "oath_iron", "netherite_sword", "goal",
     "The Verdict", "Win a duel inside your own realm.",
     "Le verdict", "Gagne un duel à l'intérieur de ton royaume."),
    ("throne", "bank", "respawn_anchor", "goal",
     "Seat of Ash", "Sit on your Throne and let the realm stitch you back together.",
     "Siège de cendre", "Assieds-toi sur ton Trône et laisse le royaume te recoudre."),
    ("reprieve", "oath_vigil", "golden_apple", "goal",
     "Not Today", "Hold an ally back from the edge of death.",
     "Pas aujourd'hui", "Retiens un allié au bord de la mort."),
]
for (aid, parent, icon, frame, en_t, en_d, fr_t, fr_d) in ADV:
    disp = {"icon": {"id": f"minecraft:{icon}"},
            "title": T(f"rvn.adv.{aid}.t", en_t, fr_t),
            "description": dict(T(f"rvn.adv.{aid}.d", en_d, fr_d), color="#E8E1CF"),
            "frame": frame, "show_toast": True, "announce_to_chat": False, "hidden": False}
    adv = {"display": disp, "criteria": {"granted": {"trigger": "minecraft:impossible"}}}
    if parent:
        adv["parent"] = f"{NS}:revenant/{parent}"
    else:
        disp["background"] = f"{NS}:textures/gui/advancements/ash.png"
    wjson(f"data/{NS}/advancement/revenant/{aid}.json", adv)

# Les moments où on les accorde.
hook("origin/gained", f"advancement revoke @s from {NS}:revenant/root\n" + grant("root"))
hook("origin/added", grant("root"))
hook("origin/lost", f"advancement revoke @s from {NS}:revenant/root")
hook("vessel/to_shade", grant("shade"))
hook("vessel/count", f"execute if score @s rvn.vessel matches 4 unless entity @s[advancements={{{NS}:revenant/fortress=true}}] run {grant('fortress')}")
hook("souls/gain", grant("first_soul"))
hook("veil/to_domain", grant("crossing"))
hook("altar/deposit", grant("bank"))
for n in range(1, 6):
    hook("altar/raise_do", f"execute if score @s rvn.emp matches {n}.. run {grant(f'dom{n}')}")
for k in ("iron", "shadow", "veil", "vigil", "shroud"):
    hook("tick/player", f"execute if entity @s[tag=rvn.c_{k},advancements={{{NS}:revenant/oath_{k}=false}}] run {grant(f'oath_{k}')}")
hook("legion/arise_ok", grant("arise"))
hook("legion/arise_ok", f"execute if score #c rvn.tmp matches 4.. run {grant('legend')}")
hook("judgment/victory", grant("judgment"))
hook("domain/throne_sit", grant("throne"))
hook("oath/reprieve", grant("reprieve"))

# ===========================================================================
# Menu de debug : /function rvn:debug (joueur opérateur). Boutons cliquables dans le chat.
# ===========================================================================
DBG = [
    # (rangée EN, rangée FR, [(EN, FR, commande, couleur)])
    ("Body", "Corps", [
        ("[Shade]", "[Ombre]", "function rvn:debug/shade", "aqua"),
        ("[Iron ×4]", "[Fer ×4]", "function rvn:debug/kit {m:\"iron\"}", "white"),
        ("[Netherite ×4]", "[Netherite ×4]", "function rvn:debug/kit {m:\"netherite\"}", "dark_purple"),
        ("[Anchor 100 %]", "[Ancrage 100 %]", "scoreboard players set @s rvn.anchor 2000", "aqua"),
        ("[Anchor 5 %]", "[Ancrage 5 %]", "scoreboard players set @s rvn.anchor 100", "red")]),
    ("Souls", "Âmes", [
        ("[+50 carried]", "[+50 portées]", "function rvn:debug/souls", "dark_aqua"),
        ("[+500 banked]", "[+500 déposées]", "scoreboard players add @s rvn.bank 500", "aqua")]),
    ("Progress", "Progression", [
        ("[Dominion +1]", "[Emprise +1]", "function rvn:debug/dominion", "gold"),
        ("[+4 Path points]", "[+4 points de Voie]", "scoreboard players add @s rvn.sppend 4", "gold"),
        ("[+20 Path points]", "[+20 points de Voie]", "scoreboard players add @s rvn.sppend 20", "gold"),
        ("[Reset the tree]", "[Remettre l'arbre à zéro]", "scoreboard players set @s rvn.respec 1", "red")]),
    ("Legion", "Légion", [
        ("[Fill Ossuary]", "[Remplir l'Ossuaire]", "function rvn:debug/ossuary", "dark_purple"),
        ("[4 legendaries]", "[4 légendaires]", "function rvn:debug/legends", "light_purple"),
        ("[Echo: soldier]", "[Écho : soldat]", "function rvn:debug/echo {c:1}", "dark_purple"),
        ("[Echo: colossus]", "[Écho : colosse]", "function rvn:debug/echo {c:3}", "dark_purple")]),
    ("Shadows", "Ombres", [
        ("[Echo: tracker]", "[Écho : traqueur]", "function rvn:debug/echo {c:2}", "dark_purple"),
        ("[Echo: legend]", "[Écho : légende]", "function rvn:debug/echo {c:4}", "light_purple"),
        ("[4 echoes, one per model]", "[4 échos, un par modèle]", "function rvn:debug/gallery", "light_purple"),
        ("[Dismiss the Legion]", "[Renvoyer la Légion]", "function rvn:legion/dismiss", "red")]),
    ("Ascension", "Ascension", [
        ("[+1]", "[+1]", "function rvn:debug/ascend {n:1}", "aqua"),
        ("[+5]", "[+5]", "function rvn:debug/ascend {n:5}", "aqua"),
        ("[+25]", "[+25]", "function rvn:debug/ascend {n:25}", "aqua"),
        ("[Buy a rank (real cost)]", "[Acheter un rang (vrai coût)]", "function rvn:ascend/try", "gold"),
        ("[Back to 0]", "[Retour à 0]", "function rvn:debug/ascend_reset", "red")]),
    ("Shroud", "Linceul", [
        ("[Shadowmeld now]", "[Fondu maintenant]", "function rvn:shroud/meld", "dark_aqua"),
        ("[Phantom Step on/off]", "[Pas fantôme oui/non]", "function rvn:debug/toggle {t:\"rvn.p_phantom\"}", "aqua"),
        ("[The Unseen on/off]", "[L'Invisible oui/non]", "function rvn:debug/toggle {t:\"rvn.p_wraith\"}", "aqua"),
        ("[Dummy]", "[Mannequin]", "function rvn:debug/dummy {hp:100}", "white"),
        ("[Dummy at 25 %]", "[Mannequin à 25 %]", "function rvn:debug/dummy {hp:25}", "white"),
        ("[Clear dummies]", "[Retirer les mannequins]", "kill @e[type=minecraft:husk,tag=rvn.dummy]", "red")]),
    ("Realm", "Royaume", [
        ("[Go to my realm]", "[Aller au royaume]", "function rvn:veil/to_domain", "dark_aqua"),
        ("[Come back]", "[Revenir]", "function rvn:veil/back", "dark_aqua"),
        ("[Altar menu]", "[Menu de l'Autel]", "function rvn:debug/altar", "gold")]),
    ("World", "Monde", [
        ("[Day]", "[Jour]", "time set day", "yellow"),
        ("[Night]", "[Nuit]", "time set midnight", "blue"),
        ("[Forget advancements]", "[Oublier les avancements]", "function rvn:debug/forget", "red"),
        ("[Reset Revenant]", "[Réinitialiser]", "function rvn:debug/reset", "red")]),
]
lines = ["    # rvn:debug — menu de test. Chaque bouton lance une commande (il faut être opérateur).",
         '    tellraw @s ["\\n",{"translate":"rvn.dbg.title","fallback":"REVENANT · DEBUG","color":"gold","bold":true}]']
L("rvn.dbg.title", "REVENANT · DEBUG", "REVENANT · DEBUG")
for ri, (ren, rfr, btns) in enumerate(DBG):
    L(f"rvn.dbg.r{ri}", ren, rfr)
    parts = [f'{{"translate":"rvn.dbg.r{ri}","fallback":"{ren}","color":"#E8E1CF"}}', '" "']
    for bi, (en, fr, c, col) in enumerate(btns):
        L(f"rvn.dbg.b{ri}_{bi}", en, fr)
        cj = c.replace('"', '\\"')
        parts.append(f'{{"translate":"rvn.dbg.b{ri}_{bi}","fallback":"{en}","color":"{col}",'
                     f'"clickEvent":{{"action":"run_command","value":"/{cj}"}},'
                     f'"hoverEvent":{{"action":"show_text","contents":"/{cj}"}}}}')
        parts.append('" "')
    lines.append("    tellraw @s [" + ",".join(parts[:-1]) + "]")
lines.append('    tellraw @s [{"translate":"rvn.dbg.state","fallback":"Vessel %s · Anchor %s/2000 · Souls %s (bank %s) · Dominion %s","color":"#6FECDE","with":[{"score":{"name":"@s","objective":"rvn.vessel"}},{"score":{"name":"@s","objective":"rvn.anchor"}},{"score":{"name":"@s","objective":"rvn.souls"}},{"score":{"name":"@s","objective":"rvn.bank"}},{"score":{"name":"@s","objective":"rvn.emp"}}]}]')
L("rvn.dbg.state", "Vessel %s · Anchor %s/2000 · Souls %s (bank %s) · Dominion %s",
  "Enveloppe %s · Ancrage %s/2000 · Âmes %s (dépôt %s) · Emprise %s")
lines.append('    tellraw @s [{"translate":"rvn.dbg.state2","fallback":"Ascension %s (tier %s) · Shadowmeld %s ticks · Path points %s","color":"#6FECDE","with":[{"score":{"name":"@s","objective":"rvn.asc"}},{"score":{"name":"@s","objective":"rvn.asct"}},{"score":{"name":"@s","objective":"rvn.meld"}},{"score":{"name":"@s","objective":"rvn.sppend"}}]}]')
L("rvn.dbg.state2", "Ascension %s (tier %s) · Shadowmeld %s ticks · Path points %s",
  "Ascension %s (palier %s) · Fondu %s ticks · Points de Voie %s")
lines.append('    tellraw @s {"translate":"rvn.dbg.tip","fallback":"To swear an oath: +20 Path points, then K. Echoes rise with your Rise key.","color":"dark_gray","italic":true}')
L("rvn.dbg.tip", "To swear an oath: +20 Path points, then K. Echoes rise with your Rise key.",
  "Pour prêter un serment : +20 points de Voie, puis K. Les échos se relèvent avec Relève-toi (la touche de l'Étreinte).")
wfn("debug", "\n".join(lines))

wfn("debug/gallery", """
    # rvn:debug/gallery — quatre échos en arc devant moi : soldat, traqueur, colosse, légende (un par modèle 3D).
    execute rotated ~-30 0 run function rvn:debug/echo {c:1}
    execute rotated ~-10 0 run function rvn:debug/echo {c:2}
    execute rotated ~10 0 run function rvn:debug/echo {c:3}
    execute rotated ~30 0 run function rvn:debug/echo {c:4}
""")
wfn("debug/toggle", """
    # rvn:debug/toggle {t} — allume ou éteint une étiquette de nœud (pour tester sans passer par l'arbre).
    $execute store success score #had rvn.tmp if entity @s[tag=$(t)]
    $execute if score #had rvn.tmp matches 1 run tag @s remove $(t)
    $execute if score #had rvn.tmp matches 0 run tag @s add $(t)
    $execute if entity @s[tag=$(t)] run tellraw @s {"text":"$(t) : ON","color":"green"}
    $execute unless entity @s[tag=$(t)] run tellraw @s {"text":"$(t) : OFF","color":"red"}
""")
wfn("debug/dummy", """
    # rvn:debug/dummy {hp} — un mannequin immobile de 100 PV max, à 3 blocs devant ; ses PV s'affichent en bas.
    $execute positioned ^ ^ ^3 run summon minecraft:husk ~ ~ ~ {NoAI:1b,PersistenceRequired:1b,Silent:1b,Tags:["rvn.dummy"],attributes:[{id:"minecraft:generic.max_health",base:100d}],Health:$(hp)f,CustomName:'{"text":"Dummy","color":"gray"}',CustomNameVisible:1b}
""")
hook("tick/player", "\n".join([
    "execute if entity @e[type=minecraft:husk,tag=rvn.dummy,distance=..12] run function rvn:debug/dummy_hud",
]))
wfn("debug/dummy_hud", """
    # PV du mannequin le plus proche, dans la barre d'action (pour lire les dégâts).
    execute store result score #dhp rvn.tmp run data get entity @e[type=minecraft:husk,tag=rvn.dummy,distance=..12,sort=nearest,limit=1] Health 1
    title @s actionbar [{"translate":"rvn.dbg.dummy","fallback":"Dummy: %s / 100 HP","color":"gray","with":[{"score":{"name":"#dhp","objective":"rvn.tmp"},"color":"white"}]}]
""")
L("rvn.dbg.dummy", "Dummy: %s / 100 HP", "Mannequin : %s / 100 PV")

wfn("debug/shade", """
    # Retire l'armure (elle est perdue : c'est un outil de test).
    item replace entity @s armor.head with minecraft:air
    item replace entity @s armor.chest with minecraft:air
    item replace entity @s armor.legs with minecraft:air
    item replace entity @s armor.feet with minecraft:air
""")
wfn("debug/kit", """
    # rvn:debug/kit {m} — une armure complète du métal m.
    $item replace entity @s armor.head with minecraft:$(m)_helmet
    $item replace entity @s armor.chest with minecraft:$(m)_chestplate
    $item replace entity @s armor.legs with minecraft:$(m)_leggings
    $item replace entity @s armor.feet with minecraft:$(m)_boots
""")
wfn("debug/souls", """
    scoreboard players add @s rvn.souls 50
    function rvn:souls/clamp
""")
wfn("debug/dominion", f"""
    # Emprise +1 sans payer : mêmes effets qu'à l'Autel (points de Voie, Seuil, avancements).
    execute if score @s rvn.emp matches 5.. run return run tellraw @s {{"translate":"rvn.dbg.max","fallback":"Dominion is already 5.","color":"red"}}
    scoreboard players add @s rvn.bank 2000
    function rvn:altar/raise
""")
L("rvn.dbg.max", "Dominion is already 5.", "L'Emprise est déjà à 5.")
wfn("debug/ossuary", """
    scoreboard players set @s rvn.o1 3
    scoreboard players set @s rvn.o2 2
    scoreboard players set @s rvn.o3 1
    function rvn:legion/ossuary
""")
wfn("debug/legends", """
    # Donne les quatre ombres légendaires (et les marque comme prises dans ce monde).
    tag @s add rvn.l4
    tag @s add rvn.l5
    tag @s add rvn.l6
    tag @s add rvn.l7
    scoreboard players set #l4 rvn.world 1
    scoreboard players set #l5 rvn.world 1
    scoreboard players set #l6 rvn.world 1
    scoreboard players set #l7 rvn.world 1
    function rvn:legion/ossuary
""")
wfn("debug/echo", """
    # rvn:debug/echo {c} — un écho à moi, 2 blocs devant (1 soldat, 2 traqueur, 3 colosse, 4-7 légendes).
    scoreboard players operation #k rvn.tmp = @s rvn.id
    execute positioned ^ ^ ^2 run summon minecraft:marker ~ ~1 ~ {Tags:["rvn.echo","rvn.enew"]}
    $scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.ecls $(c)
    scoreboard players operation @e[type=minecraft:marker,tag=rvn.enew] rvn.eown = #k rvn.tmp
    scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.et 600
    scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.etry 3
    tag @e[type=minecraft:marker,tag=rvn.enew] remove rvn.enew
""")
wfn("debug/altar", """
    # Le menu de l'Autel sans l'Autel. Les boutons ne marchent que dans les Confins.
    tag @s add rvn.at_altar
    function rvn:altar/menu
""")
wfn("debug/forget", f"""
    advancement revoke @s from {NS}:revenant/root
    advancement grant @s only {NS}:revenant/root
""")
wfn("debug/reset", """
    # Remet les scores du Revenant à leur état de départ et vide l'arbre (points rendus puis retirés au prochain choix).
    function rvn:legion/dismiss
    function rvn:origin/gained
    scoreboard players set @s rvn.emp 0
    scoreboard players set @s rvn.bank 0
    tag @s remove rvn.l4
    tag @s remove rvn.l5
    tag @s remove rvn.l6
    tag @s remove rvn.l7
    scoreboard players set @s rvn.respec 2
""")
