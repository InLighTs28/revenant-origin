# ===========================================================================
# 4 sexies. L'Ascension : le potentiel sans fin (exécuté DANS rvn_build.py, après rvn_hud.py)
# ===========================================================================
# Après l'Emprise V, le Revenant peut continuer à grandir pour toujours, sans devenir intouchable.
#
#   Rang n → n+1 : coûte 400 + 100 × n âmes déposées (coût qui monte : 500, 600, 700...).
#   Les bonus suivent le PALIER t = ⌊√rang⌋ (rangs 1, 4, 9, 16, 25, 36...) : chaque palier coûte
#   de plus en plus de rangs. Au rang 100 (≈ 535 000 âmes), t = 10 seulement.
#     - le Revenant : +1 point de vie max par palier (rang 100 → +5 cœurs) ;
#     - ses ombres  : +2 points de vie max et +0,25 de dégâts par palier (rang 100 → +20 PV, +2,5 dégâts).
#   Rien ne touche aux autres joueurs, ni au nombre d'ombres actives (toujours 5 au plus).
#   Tous les 10 rangs : un titre (cosmétique), pour que la progression se voie et se raconte.
#
# Technique : « attribute ... modifier add » n'accepte pas de score. On passe par une fonction MACRO :
# la valeur est rangée dans un stockage (storage) puis injectée dans la commande avec $(v).

wfn("ascend/try", f"""
    # rvn:ascend/try — bouton de l'Autel. Seulement après l'Emprise V.
    execute unless score @s rvn.emp matches 5.. run return run tellraw @s {{"translate":"rvn.asc.locked","fallback":"Only an absolute Dominion can rise further.","color":"dark_gray"}}
    function rvn:ascend/cost
    execute if score @s rvn.bank < #cost rvn.tmp run return run tellraw @s {{"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}}
    scoreboard players operation @s rvn.bank -= #cost rvn.tmp
    scoreboard players add @s rvn.asc 1
    function rvn:ascend/apply
    title @s title {{"translate":"rvn.asc.title","fallback":"Ascension","color":"aqua"}}
    title @s subtitle [{{"translate":"rvn.asc.rank","fallback":"Rank %s","color":"gray","with":[{{"score":{{"name":"@s","objective":"rvn.asc"}},"color":"white"}}]}}]
    function rvn:ascend/titles
    playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 0.8 0.5
    particle minecraft:soul_fire_flame ~ ~1 ~ 0.6 1.2 0.6 0.04 80
    particle minecraft:end_rod ~ ~1 ~ 0.4 1 0.4 0.02 20
    function rvn:altar/menu
""")
wfn("ascend/cost", """
    # rvn:ascend/cost — #cost = 400 + 100 × rang actuel.
    scoreboard players set #100 rvn.tmp 100
    scoreboard players operation #cost rvn.tmp = @s rvn.asc
    scoreboard players operation #cost rvn.tmp *= #100 rvn.tmp
    scoreboard players add #cost rvn.tmp 400
""")
wfn("ascend/apply", """
    # rvn:ascend/apply — recalcule le palier t = ⌊√rang⌋ et le bonus de vie du Revenant.
    # Racine entière par simple montée : on cherche le plus grand t tel que (t+1)² > rang.
    scoreboard players set @s rvn.asct 0
    function rvn:ascend/sqrt
    execute store result storage rvn:asc v int 1 run scoreboard players get @s rvn.asct
    function rvn:ascend/hp with storage rvn:asc
""")
wfn("ascend/sqrt", """
    # rvn:ascend/sqrt — monte t tant que (t+1)² ≤ rang (au plus ~30 tours pour le rang 999).
    scoreboard players operation #n rvn.tmp = @s rvn.asct
    scoreboard players add #n rvn.tmp 1
    scoreboard players operation #sq rvn.tmp = #n rvn.tmp
    scoreboard players operation #sq rvn.tmp *= #n rvn.tmp
    execute if score #sq rvn.tmp <= @s rvn.asc run scoreboard players add @s rvn.asct 1
    execute if score #sq rvn.tmp <= @s rvn.asc run function rvn:ascend/sqrt
""")
wfn("ascend/hp", """
    # rvn:ascend/hp {v} — +v points de vie max (remplace l'ancien bonus : un seul modificateur rvn:ascension).
    attribute @s minecraft:generic.max_health modifier remove rvn:ascension
    $attribute @s minecraft:generic.max_health modifier add rvn:ascension $(v) add_value
""")
# Les ombres : au moment où elles se lèvent, elles prennent la force du palier de leur maître.
wfn("ascend/shadow", """
    # rvn:ascend/shadow {hp, dmg} — en tant que l'ombre qui vient d'apparaître.
    $attribute @s minecraft:generic.max_health modifier add rvn:ascension $(hp) add_value
    $attribute @s minecraft:generic.attack_damage modifier add rvn:ascension $(dmg) add_value
""")
hook("legion/bind", "\n".join([
    "# L'Ascension du maître (rvn_ascend.py) : +2 PV et +0,25 dégâts par palier.",
    "execute if score @p[tag=rvn.owner] rvn.asct matches 1.. store result storage rvn:asc hp int 2 run scoreboard players get @p[tag=rvn.owner] rvn.asct",
    "execute if score @p[tag=rvn.owner] rvn.asct matches 1.. store result storage rvn:asc dmg double 0.25 run scoreboard players get @p[tag=rvn.owner] rvn.asct",
    "execute if score @p[tag=rvn.owner] rvn.asct matches 1.. run function rvn:ascend/shadow with storage rvn:asc",
]))

ATITLES = [(10, "Ascendant", "Ascendant"), (25, "Hollow Saint", "Saint creux"), (50, "The Unending", "L'Infini"),
           (100, "Throne Beyond Death", "Trône d'outre-mort"), (250, "What the Veil Fears", "Ce que craint le Voile")]
tl = ["    # rvn:ascend/titles — un titre aux rangs ronds (cosmétique)."]
for r, en, fr in ATITLES:
    L(f"rvn.asc.t{r}", en, fr)
    tl.append(f'    execute if score @s rvn.asc matches {r} run tellraw @a [{{"selector":"@s","color":"gray"}},{{"text":" · ","color":"dark_gray"}},{{"translate":"rvn.asc.t{r}","fallback":"{en}","color":"aqua","italic":true}}]')
wfn("ascend/titles", "\n".join(tl))
L("rvn.asc.locked", "Only an absolute Dominion can rise further.", "Seule une Emprise absolue peut s'élever encore.")
L("rvn.asc.title", "Ascension", "Ascension")
L("rvn.asc.rank", "Rank %s", "Rang %s")
L("rvn.menu.ascend", "[Ascend · %s souls]", "[S'élever · %s âmes]")
L("rvn.menu.asc_state", "Ascension rank %s · tier %s", "Rang d'Ascension %s · palier %s")

# Le bouton dans le menu de l'Autel (n° 51), et l'aiguillage.
hook("altar/menu", "\n".join([
    "function rvn:ascend/cost",
    'execute if score @s rvn.emp matches 5.. run tellraw @s [{"translate":"rvn.menu.asc_state","fallback":"Ascension rank %s · tier %s","color":"dark_aqua","with":[{"score":{"name":"@s","objective":"rvn.asc"},"color":"aqua"},{"score":{"name":"@s","objective":"rvn.asct"},"color":"aqua"}]}]',
    'execute if score @s rvn.emp matches 5.. run tellraw @s [{"translate":"rvn.menu.ascend","fallback":"[Ascend · %s souls]","color":"aqua","with":[{"score":{"name":"#cost","objective":"rvn.tmp"}}],"clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 51"}}]',
]))
hook("altar/do", "execute if score @s rvn.menu matches 51 run function rvn:ascend/try")
hook("load", "scoreboard objectives add rvn.asc dummy\nscoreboard objectives add rvn.asct dummy")
# Le bonus de vie est un modificateur d'attribut : il survit à la mort, mais on le remet par sécurité
# à chaque fois que l'origine est (re)donnée, et on l'enlève si on la perd.
hook("origin/added", "scoreboard players add @s rvn.asc 0\nfunction rvn:ascend/apply")
hook("origin/lost", "attribute @s minecraft:generic.max_health modifier remove rvn:ascension")
hook("tick/player", "scoreboard players add @s rvn.asc 0")

# Avancement.
wjson(f"data/{NS}/advancement/revenant/ascend.json", {
    "parent": f"{NS}:revenant/dom5",
    "display": {"icon": {"id": "minecraft:end_crystal"},
                "title": T("rvn.adv.ascend.t", "Beyond the Absolute", "Par-delà l'absolu"),
                "description": dict(T("rvn.adv.ascend.d", "Dominion was only the first throne. Rise once more.",
                                      "L'Emprise n'était que le premier trône. Élève-toi encore."), color="#E8E1CF"),
                "frame": "challenge", "show_toast": True, "announce_to_chat": False, "hidden": False},
    "criteria": {"granted": {"trigger": "minecraft:impossible"}}})
hook("ascend/try", "advancement grant @s only rvn:revenant/ascend")

# Debug.
wfn("debug/ascend", """
    # rvn:debug/ascend {n} — Emprise V, puis +n rangs d'Ascension (gratuits).
    scoreboard players set @s rvn.emp 5
    $scoreboard players add @s rvn.asc $(n)
    function rvn:ascend/apply
    function rvn:ascend/titles
    tellraw @s [{"text":"Ascension → ","color":"gray"},{"score":{"name":"@s","objective":"rvn.asc"},"color":"aqua"},{"text":" · tier ","color":"gray"},{"score":{"name":"@s","objective":"rvn.asct"},"color":"aqua"}]
""")
wfn("debug/ascend_reset", """
    # rvn:debug/ascend_reset — Ascension à 0 (et les bonus retirés).
    scoreboard players set @s rvn.asc 0
    function rvn:ascend/apply
""")

# ===========================================================================
# Debug : paliers, serments complets, niveau max (alpha.9)
# ===========================================================================
# La commande d'Apoli « apoli:skill_tree buy <joueur> <nœud> force » achète un nœud sans payer ;
# « unbuy » le retire. On s'en sert pour poser une branche entière d'un coup.
_kids = {}
for _n in NODES:
    _kids.setdefault(_n[1], []).append(_n[0])


def _branch(root):
    out, todo = [], [root]
    while todo:
        n = todo.pop(0)
        out.append(n)
        todo += _kids.get(n, [])
    return out


_ALL = [n for o in OATHS for n in _branch(o)]
wfn("debug/tree_clear", "\n".join(
    ["    # rvn:debug/tree_clear — retire tous les nœuds (les enfants d'abord)."] +
    [f"    apoli:skill_tree unbuy @s {NS}:{n}" for n in reversed(_ALL)]))
for o in OATHS:
    k = o.split("_")[1]
    wfn(f"debug/oath_{k}", "\n".join(
        [f"    # rvn:debug/oath_{k} — change de serment : vide l'arbre, puis pose toute la branche {k}, clé comprise.",
         "    function rvn:debug/tree_clear"] +
        [f"    apoli:skill_tree buy @s {NS}:{n} force" for n in _branch(o)] +
        [f'    tellraw @s {{"translate":"rvn.dbg.oath_ok","fallback":"Whole branch sworn: %s","color":"green","with":["{k}"]}}']))
L("rvn.dbg.oath_ok", "Whole branch sworn: %s", "Branche entière prêtée : %s")
wfn("debug/dom", """
    # rvn:debug/dom {n} — fixe l'Emprise (0 à 5) sans passer par l'Autel. Les points de Voie ne sont pas donnés.
    $scoreboard players set @s rvn.emp $(n)
    tellraw @s [{"text":"Dominion → ","color":"gray"},{"score":{"name":"@s","objective":"rvn.emp"},"color":"gold"}]
""")
wfn("debug/max", """
    # rvn:debug/max — tout au maximum : Emprise V, Ascension 250, armure de netherite, Ossuaire plein,
    # les quatre légendes, la Marée chargée. Le serment, lui, se choisit avec les boutons « Serment ».
    scoreboard players set @s rvn.emp 5
    scoreboard players set @s rvn.asc 250
    function rvn:ascend/apply
    function rvn:debug/kit {m:"netherite"}
    scoreboard players set @s rvn.anchor 2000
    scoreboard players add @s rvn.bank 5000
    function rvn:debug/ossuary
    function rvn:debug/legends
    tellraw @s {"translate":"rvn.dbg.max_ok","fallback":"Everything at maximum. Now pick an oath.","color":"gold"}
""")
L("rvn.dbg.max_ok", "Everything at maximum. Now pick an oath.", "Tout est au maximum. Choisis maintenant un serment.")


def _row(key, en, fr, btns):
    L(f"rvn.dbg.{key}", en, fr)
    parts = [f'{{"translate":"rvn.dbg.{key}","fallback":"{en}","color":"#E8E1CF"}}']
    for i, (ben, bfr, c, col) in enumerate(btns):
        L(f"rvn.dbg.{key}{i}", ben, bfr)
        cj = c.replace('"', '\\"')
        parts.append(f'" ",{{"translate":"rvn.dbg.{key}{i}","fallback":"{ben}","color":"{col}",'
                     f'"clickEvent":{{"action":"run_command","value":"/{cj}"}},'
                     f'"hoverEvent":{{"action":"show_text","contents":"/{cj}"}}}}')
    return "tellraw @s [" + ",".join(parts) + "]"


hook("debug", "\n".join([
    _row("rdom", "Dominion", "Emprise",
         [(f"[{r}]", f"[{r}]", f"function rvn:debug/dom {{n:{n}}}", "gold")
          for n, r in enumerate(["0", "I", "II", "III", "IV", "V"])]),
    _row("roath", "Oath (whole branch)", "Serment (branche entière)",
         [("[Iron]", "[Fer]", "function rvn:debug/oath_iron", "white"),
          ("[Shadows]", "[Ombres]", "function rvn:debug/oath_shadow", "dark_purple"),
          ("[Veil]", "[Voile]", "function rvn:debug/oath_veil", "dark_aqua"),
          ("[Vigil]", "[Veille]", "function rvn:debug/oath_vigil", "aqua"),
          ("[Shroud]", "[Linceul]", "function rvn:debug/oath_shroud", "dark_gray"),
          ("[Empty the tree]", "[Vider l'arbre]", "function rvn:debug/tree_clear", "red")]),
    _row("rspirit", "Spirit", "Esprit",
         [("[Be undone]", "[Être défait]", "function rvn:spirit/expel", "dark_aqua"),
          ("[Skip reforming]", "[Finir la reformation]", "scoreboard players set @s rvn.reform 1", "aqua"),
          ("[Open the Breach]", "[Ouvrir la Brèche]", "function rvn:breach/menu", "dark_aqua")]),
    _row("rcall", "Calling", "Appel",
         [("[Call by true name]", "[Appel au vrai nom]", "function rvn:debug/call {k:1}", "dark_aqua"),
          ("[Call by false name]", "[Appel au faux nom]", "function rvn:debug/call {k:2}", "dark_red"),
          ("[Paper with my true name]", "[Papier à mon vrai nom]", "function rvn:debug/true_name", "white"),
          ("[Whisper]", "[Murmurer]", "function rvn:call/whisper", "gray")]),
    _row("rbound", "Worlds", "Mondes",
         [("[Bind Overworld]", "[Lier à l'Overworld]", "function rvn:bound/set_o", "green"),
          ("[Bind Nether]", "[Lier au Nether]", "function rvn:bound/set_n", "red"),
          ("[Bind End]", "[Lier à l'End]", "function rvn:bound/set_e", "light_purple"),
          ("[Soul Shore]", "[Rivage des âmes]", "function rvn:nether/descend", "red"),
          ("[Witch call]", "[Appel de sorcière]", "function rvn:npc/ring", "dark_red"),
          ("[5 scrolls]", "[5 parchemins]", "function rvn:debug/scrolls", "white")]),
    _row("rmax", "Max", "Max",
         [("[EVERYTHING AT MAX]", "[TOUT AU MAX]", "function rvn:debug/max", "gold")]),
]))
