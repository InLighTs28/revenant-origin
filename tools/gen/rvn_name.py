# ===========================================================================
# 4 quaterdecies. Le Nom scellé et les termes du Revenant
# (exécuté DANS rvn_build.py, tout à la fin, après rvn_pact.py)
# ===========================================================================
# LE NOM SCELLÉ — le vrai nom n'est plus un mot. C'est un sceau secret (rvn.seal, un nombre tiré au
# hasard que personne ne voit jamais, pas même le Revenant). Partout où il s'affiche, il est illisible
# (texte « obfuscated »). On ne peut donc ni le dire, ni l'écrire, ni le partager dans le chat.
# Le Revenant choisit sa FORME (longueur, teinte) : c'est ce qu'on voit de lui, brouillé.
# Le nom ne voyage que dans des EMPREINTES : un objet (papier) qui porte le sceau. Le Revenant :
#   - grave une Empreinte (Autel, 10 âmes déposées) : il la donne à qui il veut, de la main à la main ;
#   - la souffle (Autel, 20 âmes) : une Empreinte tombe aux pieds d'un vivant au hasard ;
#   - change de nom (Autel, 60 âmes) : nouveau sceau, toutes les Empreintes qui circulent deviennent fausses.
# L'APPEL — on jette une Empreinte dans un feu de camp des âmes. Bon sceau : vrai nom. Toute autre
# Empreinte, ou un papier renommé à l'enclume : faux nom (et l'âme de l'invocateur est due).
# LES TERMES — au vrai nom, c'est le Revenant qui fixe ce qu'il exige ; l'invocateur accepte ou refuse :
#   Des années : 10 niveaux · un jour.   Du sang : −3 cœurs · trois jours.
#   Une âme : rien tout de suite, un jour ; mais si l'invocateur meurt pendant le Pacte, +60 âmes (au lieu de 25).

HUES = [("ash", "#B8B2A6", "Ash", "Cendre"), ("soul", "#6FECDE", "Soul", "Âme"),
        ("blood", "#C0504D", "Blood", "Sang"), ("void", "#9A6FE0", "Void", "Néant")]
GLYPH = "ᚱᚢᚾᛖᛋᚷᚹ"


def name_json(length_score="rvn.nlen", hue_score="rvn.nhue"):
    """Lignes « execute if score » qui choisissent le bon texte brouillé (forme × teinte)."""
    return [(n, h, json.dumps({"text": GLYPH[:n], "obfuscated": True, "color": HUES[h][1], "bold": True}, ensure_ascii=False))
            for n in (4, 7) for h in range(len(HUES))]


def show_name(target):
    out = []
    for (n, h, js) in name_json():
        out.append(f"    execute if score @s rvn.nlen matches {n} if score @s rvn.nhue matches {h} run tellraw {target} [{{\"text\":\"   \"}},{js}]")
    return "\n".join(out)


# --------------------------------------------------------------------- le sceau
wfn("name/new_seal", """
    # rvn:name/new_seal — un nouveau sceau, secret. Personne ne le voit.
    execute store result score @s rvn.seal run random value 1..2000000000
""")
wfn("name/ensure", """
    execute unless score @s rvn.seal matches 1.. run function rvn:name/new_seal
    execute unless score @s rvn.nlen matches 4.. run scoreboard players set @s rvn.nlen 4
    execute unless score @s rvn.nhue matches 0.. run scoreboard players set @s rvn.nhue 1
""")
hook("origin/added", "function rvn:name/ensure")

# l'accueil : le nom ne se lit plus
wfn("origin/welcome_now", f"""
    # rvn:origin/welcome_now — message d'accueil : ton nom brûle en toi, illisible.
    function rvn:name/ensure
    tellraw @s ["",{{"text":"\\n☠ ","color":"dark_gray"}},{{"translate":"rvn.msg.welcome1","fallback":"The grey had no feast hall. You refused to fade.","color":"gray","italic":true}}]
    tellraw @s {{"translate":"rvn.name.w1","fallback":"Your living name is ash. Your true name burns in you, and no tongue can hold it:","color":"gray"}}
{show_name("@s")}
    tellraw @s {{"translate":"rvn.name.w2","fallback":"Give it a shape at your Altar. Only its Marks can carry it to the living.","color":"dark_gray"}}
    tellraw @s [{{"translate":"rvn.msg.welcome3","fallback":"Put on the husk of iron, or fade. Sneak + secondary power: cross the veil.","color":"dark_gray"}}]
    playsound minecraft:ambient.soul_sand_valley.mood player @s ~ ~ ~ 1 0.6
""")
L("rvn.name.w1", "Your living name is ash. Your true name burns in you, and no tongue can hold it:",
  "Ton nom de vivant n'est que cendre. Ton vrai nom brûle en toi, et aucune langue ne peut le tenir :")
L("rvn.name.w2", "Give it a shape at your Altar. Only its Marks can carry it to the living.",
  "Donne-lui une forme à ton Autel. Seules ses Empreintes peuvent le porter aux vivants.")

# --------------------------------------------------------------------- l'Empreinte
L("rvn.name.lore1", "A true name. The eye slides off it.", "Un vrai nom. Le regard glisse dessus.")
L("rvn.name.lore2", "Give it to the blue fire to call its owner.", "Donne-la au feu bleu pour appeler son maître.")
L("rvn.name.mark", "Mark of a Name", "Empreinte d'un Nom")
LORE_MARK = ("[" + ",".join("'" + json.dumps(d, ensure_ascii=False) + "'" for d in [
    {"translate": "rvn.name.mark", "fallback": "Mark of a Name", "color": "#6FECDE", "italic": False},
    {"translate": "rvn.name.lore1", "fallback": "A true name. The eye slides off it.", "color": "gray", "italic": True},
    {"translate": "rvn.name.lore2", "fallback": "Give it to the blue fire to call its owner.", "color": "dark_gray", "italic": True}]) + "]")
ml = ["    # rvn:name/give_m {s} — une Empreinte (sceau $(s)) à la forme et à la teinte du Revenant (@s)."]
for (n, h, js) in name_json():
    ml.append(f"    $execute if score @s rvn.nlen matches {n} if score @s rvn.nhue matches {h} run "
              f"summon minecraft:item ~ ~0.3 ~ {{PickupDelay:10,Tags:[\"rvn.mark_new\"],Item:{{id:\"minecraft:paper\",count:1,components:{{"
              f"\"minecraft:custom_data\":{{rvn_name:$(s)}},\"minecraft:item_name\":'{js}',\"minecraft:lore\":{LORE_MARK},"
              f"\"minecraft:enchantment_glint_override\":true,\"minecraft:max_stack_size\":1}}}}}}")
wfn("name/give_m", "\n".join(ml))
wfn("name/drop_here", """
    # rvn:name/drop_here — en tant que le Revenant, à l'endroit voulu : une Empreinte au sol.
    execute store result storage rvn:tmp nm.s int 1 run scoreboard players get @s rvn.seal
    function rvn:name/give_m with storage rvn:tmp nm
""")
wfn("name/carve", f"""
    # rvn:name/carve — Autel, 10 âmes déposées : une Empreinte, dans tes mains.
    execute if score @s rvn.bank matches ..9 run return run tellraw @s {{"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}}
    scoreboard players remove @s rvn.bank 10
    function rvn:name/drop_here
    tellraw @s {{"translate":"rvn.name.carved","fallback":"You press your name into the paper. Give it to whom you choose.","color":"#9FE8DE","italic":true}}
    playsound minecraft:block.sculk_catalyst.bloom player @s ~ ~ ~ 1 0.6
""")
L("rvn.name.carved", "You press your name into the paper. Give it to whom you choose.",
  "Tu imprimes ton nom dans le papier. Donne-le à qui tu choisis.")
wfn("call/whisper", f"""
    # rvn:call/whisper — Autel, 20 âmes déposées : une Empreinte tombe aux pieds d'un vivant au hasard.
    execute if score @s rvn.bank matches ..19 run return run tellraw @s {{"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}}
    execute unless entity @a[tag=!rvn.is_rvn] run return run tellraw @s {{"translate":"rvn.name.nobody","fallback":"There is no one alive to hear you.","color":"dark_gray"}}
    scoreboard players remove @s rvn.bank 20
    tag @a remove rvn.w_to
    tag @r[tag=!rvn.is_rvn] add rvn.w_to
    execute at @p[tag=rvn.w_to] run function rvn:name/drop_here
    tellraw @a[tag=rvn.w_to] {{"translate":"rvn.name.fell","fallback":"Something falls from nowhere at your feet. It is hard to look at.","color":"dark_aqua","italic":true}}
    execute as @a[tag=rvn.w_to] at @s run playsound minecraft:ambient.soul_sand_valley.additions player @s ~ ~ ~ 1 0.7
    tellraw @s {{"translate":"rvn.name.whispered","fallback":"Your Mark falls somewhere among the living. You do not know where.","color":"#9FE8DE","italic":true}}
    tag @a remove rvn.w_to
""")
L("rvn.name.nobody", "There is no one alive to hear you.", "Il n'y a aucun vivant pour t'entendre.")
L("rvn.name.fell", "Something falls from nowhere at your feet. It is hard to look at.",
  "Quelque chose tombe de nulle part à tes pieds. C'est difficile à regarder.")
L("rvn.name.whispered", "Your Mark falls somewhere among the living. You do not know where.",
  "Ton Empreinte tombe quelque part parmi les vivants. Tu ne sais pas où.")
wfn("name/rename", f"""
    # rvn:name/rename — Autel, 60 âmes déposées : un nouveau sceau. Les Empreintes en circulation mentent.
    execute if score @s rvn.bank matches ..59 run return run tellraw @s {{"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}}
    scoreboard players remove @s rvn.bank 60
    function rvn:name/new_seal
    tellraw @s {{"translate":"rvn.name.renamed","fallback":"You burn your old name. Every Mark that carried it now lies.","color":"#C0504D","italic":true}}
    playsound minecraft:entity.wither.ambient player @s ~ ~ ~ 0.6 0.5
""")
L("rvn.name.renamed", "You burn your old name. Every Mark that carried it now lies.",
  "Tu brûles ton ancien nom. Chaque Empreinte qui le portait ment désormais.")
wfn("name/shape", """
    # rvn:name/shape {k} — la forme du nom : 1 = court, 2 = long, 10..13 = teinte. Gratuit.
    $scoreboard players set #k rvn.tmp $(k)
    execute if score #k rvn.tmp matches 1 run scoreboard players set @s rvn.nlen 4
    execute if score #k rvn.tmp matches 2 run scoreboard players set @s rvn.nlen 7
    execute if score #k rvn.tmp matches 10..13 run scoreboard players operation @s rvn.nhue = #k rvn.tmp
    execute if score #k rvn.tmp matches 10..13 run scoreboard players remove @s rvn.nhue 10
    function rvn:altar/menu
""")

# --------------------------------------------------------------------- le menu de l'Autel
_mp = os.path.join(DP, "data", NS, "function", "altar", "menu.mcfunction")
_m = open(_mp, encoding="utf-8").read().split("\n")
_wi = next(i for i, l in enumerate(_m) if '"rvn.menu.whisper"' in l)
def _b(key, en, fr, color, val, hen, hfr):
    L(key, en, fr)
    L(key + "_h", hen, hfr)
    return json.dumps({"translate": key, "fallback": en, "color": color,
                       "clickEvent": {"action": "run_command", "value": f"/trigger rvn.menu set {val}"},
                       "hoverEvent": {"action": "show_text", "contents": {"translate": key + "_h", "fallback": hen}}}, ensure_ascii=False)
L("rvn.name.sec", "Your name, unreadable:", "Ton nom, illisible :")
name_lines = [f'tellraw @s ["   ",{{"translate":"rvn.name.sec","fallback":"Your name, unreadable:","color":"gray"}}]']
for (n, h, js) in name_json():
    name_lines.append(f'execute if score @s rvn.nlen matches {n} if score @s rvn.nhue matches {h} run tellraw @s ["     ",{js}]')
shape = ['"   "', _b("rvn.name.short", "[Short]", "[Court]", "gray", 91, "A short name.", "Un nom court."),
         '" "', _b("rvn.name.long", "[Long]", "[Long]", "gray", 92, "A long name.", "Un nom long."), '"  "']
for i, (k, col, en, fr) in enumerate(HUES):
    shape += [_b(f"rvn.name.hue_{k}", f"[{en}]", f"[{fr}]", col, 100 + i, f"Your name burns the colour of {en.lower()}.",
                 f"Ton nom brûle couleur {fr.lower()}."), '" "']
name_lines.append("tellraw @s [" + ",".join(shape) + "]")
name_lines.append('tellraw @s ["   ",' + _b("rvn.name.b_carve", "[Carve a Mark · 10]", "[Graver une Empreinte · 10]", "dark_aqua", 93,
    "A Mark of your name, in your hands. Give it to whom you choose: whoever burns it in the blue fire calls you by your true name.",
    "Une Empreinte de ton nom, dans tes mains. Donne-la à qui tu veux : qui la brûle dans le feu bleu t'appelle par ton vrai nom.")
    + ',"  ",' + _b("rvn.menu.whisper", "[Let a Mark fall · 20]", "[Laisser tomber une Empreinte · 20]", "dark_aqua", 73,
    "A Mark falls at the feet of a living player chosen at random. You will not know who.",
    "Une Empreinte tombe aux pieds d'un vivant tiré au hasard. Tu ne sauras pas qui.")
    + ',"  ",' + _b("rvn.name.b_rename", "[Burn your name · 60]", "[Brûler ton nom · 60]", "#C0504D", 94,
    "A new true name. Every Mark already out there becomes a false name: whoever calls with one owes you their soul.",
    "Un nouveau vrai nom. Chaque Empreinte déjà en circulation devient un faux nom : qui appelle avec elle te doit son âme.") + "]")
_m[_wi:_wi + 1] = name_lines
open(_mp, "w", encoding="utf-8", newline="\n").write("\n".join(_m))
_dp = os.path.join(DP, "data", NS, "function", "altar", "do.mcfunction")
_d = open(_dp, encoding="utf-8").read().rstrip("\n").split("\n")
_d[1:1] = ["execute if score @s rvn.menu matches 91 run function rvn:name/shape {k:1}",
           "execute if score @s rvn.menu matches 92 run function rvn:name/shape {k:2}",
           "execute if score @s rvn.menu matches 100 run function rvn:name/shape {k:10}",
           "execute if score @s rvn.menu matches 101 run function rvn:name/shape {k:11}",
           "execute if score @s rvn.menu matches 102 run function rvn:name/shape {k:12}",
           "execute if score @s rvn.menu matches 103 run function rvn:name/shape {k:13}",
           "execute if score @s rvn.menu matches 93 run function rvn:name/carve",
           "execute if score @s rvn.menu matches 94 run function rvn:name/rename"]
open(_dp, "w", encoding="utf-8", newline="\n").write("\n".join(_d) + "\n")

# --------------------------------------------------------------------- l'Appel lit le sceau
wfn("call/item", """
    # rvn:call/item — en tant qu'un objet posé dans un feu de camp des âmes. Porte-t-il un nom ?
    execute if data entity @s Item.components."minecraft:custom_data".rvn_contract run return 0
    execute if data entity @s Item.components."minecraft:custom_data".rvn_scroll run return 0
    # #cn : -2 = rien, -1 = un faux nom (papier renommé, ou Empreinte d'un autre sceau), 1 = une Empreinte
    scoreboard players set #cn rvn.tmp -2
    execute if data entity @s Item.components."minecraft:custom_name" run scoreboard players set #cn rvn.tmp -1
    execute if data entity @s Item.components."minecraft:custom_data".rvn_name run scoreboard players set #cn rvn.tmp 1
    execute if score #cn rvn.tmp matches -2 run return 0
    scoreboard players set #seal rvn.tmp 0
    execute if score #cn rvn.tmp matches 1 store result score #seal rvn.tmp run data get entity @s Item.components."minecraft:custom_data".rvn_name
    tag @a remove rvn.caller_new
    tag @p[distance=..8,tag=!rvn.is_rvn] add rvn.caller_new
    execute unless entity @a[tag=rvn.caller_new] run return 0
    execute unless entity @p[tag=rvn.caller_new,advancements={rvn:calling/s1=true,rvn:calling/s2=true,rvn:calling/s3=true}] run tellraw @p[tag=rvn.caller_new] {"translate":"rvn.call.unread","fallback":"The blue fire does not know you. (Gather the first three Scrolls of the Calling.)","color":"dark_gray","italic":true}
    execute unless entity @p[tag=rvn.caller_new,advancements={rvn:calling/s1=true,rvn:calling/s2=true,rvn:calling/s3=true}] run return run tag @a remove rvn.caller_new
    function rvn:call/open
    kill @s
""")
_op = os.path.join(DP, "data", NS, "function", "call", "open.mcfunction")
_o = open(_op, encoding="utf-8").read()
_o = _o.replace("if score @s rvn.name = #cn rvn.tmp", "if score @s rvn.seal = #seal rvn.tmp")
open(_op, "w", encoding="utf-8", newline="\n").write(_o)
wfn("debug/true_name", """
    # rvn:debug/true_name — une Empreinte de ton nom (pour tester l'Appel avec un ami).
    function rvn:name/ensure
    function rvn:name/drop_here
""")

# --------------------------------------------------------------------- les termes, choisis par le Revenant
L("rvn.call.true", "%s burns the Mark of your true name. If you answer, you will name your terms, and be bound to serve.",
  "%s brûle l'Empreinte de ton vrai nom. Si tu réponds, tu fixeras tes termes, et tu seras lié pour servir.")
L("rvn.call.false", "%s calls you with a Mark that is not yours. Nothing will hold you.",
  "%s t'appelle avec une Empreinte qui n'est pas la tienne. Rien ne te retiendra.")
_rp = os.path.join(DP, "data", NS, "function", "call", "ring.mcfunction")
_r = open(_rp, encoding="utf-8").read()
_r = re.sub(r'("translate":"rvn\.call\.true","fallback":")[^"]*"', lambda m: m.group(1) + LANG["en_us"]["rvn.call.true"] + '"', _r)
_r = re.sub(r'("translate":"rvn\.call\.false","fallback":")[^"]*"', lambda m: m.group(1) + LANG["en_us"]["rvn.call.false"] + '"', _r)
open(_rp, "w", encoding="utf-8", newline="\n").write(_r)

wfn("call/pact", f"""
    # rvn:call/pact — en tant que le Revenant, arrivé au cercle par son vrai nom : il fixe ses termes.
    tag @a remove rvn.ctr_wait
    tag @a[tag=rvn.caller] add rvn.ctr_wait
    scoreboard players set @a[tag=rvn.ctr_wait] rvn.pactw 2400
    tag @s add rvn.pact_wait
    scoreboard players set @s rvn.pdem 0
    scoreboard players enable @s rvn.menu
    tellraw @s ["\\n",{BAR}]
    tellraw @s [{HEAD},{C("rvn.terms.head", "NAME YOUR TERMS", "FIXE TES TERMES", "#6FECDE", bold=True)}]
    tellraw @s [{HEAD},{C("rvn.terms.d", "They hold your name. You must serve, but you choose what it costs them.", "Il tient ton nom. Tu dois servir, mais c'est toi qui fixes ce que ça lui coûte.", "gray", italic=True)}]
    tellraw @s ["  ",{btn("rvn.terms.years", "[Years · one day]", "[Des années · un jour]", "#9FE8DE", "/trigger rvn.menu set 85", "Demand 10 of their experience levels. The Pact lasts one day (20 min).", "Exiger 10 de ses niveaux d'expérience. Le Pacte dure un jour (20 min).")},"  ",{btn("rvn.terms.blood", "[Blood · three days]", "[Du sang · trois jours]", "#C0504D", "/trigger rvn.menu set 86", "Demand 3 of their hearts for as long as the Pact holds: three days (1 h).", "Exiger 3 de ses cœurs tant que le Pacte tient : trois jours (1 h).")},"  ",{btn("rvn.terms.soul", "[A soul · one day]", "[Une âme · un jour]", "#9A6FE0", "/trigger rvn.menu set 87", "Nothing now. But if they die while the Pact holds, their soul is yours: +60 instead of +25.", "Rien tout de suite. Mais s'il meurt pendant le Pacte, son âme est à toi : +60 au lieu de +25.")}]
    tellraw @s [{BAR}]
    tellraw @a[tag=rvn.ctr_wait] [{HEAD},{C("rvn.terms.wait", "It has come. It is naming its terms...", "Il est venu. Il fixe ses termes...", "#6FECDE", italic=True)}]
    tag @a remove rvn.caller
""")
wfn("pact/terms", f"""
    # rvn:pact/terms — en tant que le Revenant ; rvn.menu = 85, 86 ou 87.
    execute unless entity @s[tag=rvn.pact_wait] run return run scoreboard players set @s rvn.menu 0
    execute if score @s rvn.menu matches 85 run scoreboard players set @s rvn.pdem 1
    execute if score @s rvn.menu matches 86 run scoreboard players set @s rvn.pdem 2
    execute if score @s rvn.menu matches 87 run scoreboard players set @s rvn.pdem 3
    scoreboard players set @s rvn.menu 0
    scoreboard players enable @a[tag=rvn.ctr_wait] rvn.order
    tellraw @a[tag=rvn.ctr_wait] ["\\n",{BAR}]
    tellraw @a[tag=rvn.ctr_wait] [{HEAD},{C("rvn.pact.head", "THE PACT", "LE PACTE", "#6FECDE", bold=True)}]
    execute if score @s rvn.pdem matches 1 run tellraw @a[tag=rvn.ctr_wait] [{HEAD},{C("rvn.terms.c1", "It demands 10 of your levels. It will serve you for one day.", "Il exige 10 de tes niveaux. Il te servira un jour.", "gray", italic=True)}]
    execute if score @s rvn.pdem matches 2 run tellraw @a[tag=rvn.ctr_wait] [{HEAD},{C("rvn.terms.c2", "It demands 3 of your hearts. It will serve you for three days.", "Il exige 3 de tes cœurs. Il te servira trois jours.", "gray", italic=True)}]
    execute if score @s rvn.pdem matches 3 run tellraw @a[tag=rvn.ctr_wait] [{HEAD},{C("rvn.terms.c3", "It asks nothing now. But if you die while it serves you, your soul is its own.", "Il ne demande rien tout de suite. Mais si tu meurs pendant qu'il te sert, ton âme est à lui.", "gray", italic=True)}]
    tellraw @a[tag=rvn.ctr_wait] ["  ",{btn("rvn.terms.accept", "[Accept]", "[Accepter]", "#9FE8DE", "/trigger rvn.order set 11", "Seal the Pact on these terms.", "Sceller le Pacte à ces termes.")},"  ",{btn("rvn.terms.refuse", "[Refuse]", "[Refuser]", "dark_gray", "/trigger rvn.order set 13", "No Pact. It leaves, owing nothing.", "Pas de Pacte. Il repart sans rien te devoir.")}]
    tellraw @a[tag=rvn.ctr_wait] [{BAR}]
    tellraw @s {C("rvn.terms.sent", "Your terms are spoken. Now they choose.", "Tes termes sont dits. À lui de choisir.", "#9FE8DE", italic=True)}
""")
wfn("pact/accept", f"""
    # rvn:pact/accept — en tant que l'invocateur : il accepte les termes du Revenant.
    execute unless score @p[tag=rvn.pact_wait] rvn.pdem matches 1.. run return run tellraw @s {C("rvn.terms.notyet", "It has not named its terms yet.", "Il n'a pas encore fixé ses termes.", "dark_gray")}
    execute if score @p[tag=rvn.pact_wait] rvn.pdem matches 1 run return run function rvn:pact/pay_lvl
    execute if score @p[tag=rvn.pact_wait] rvn.pdem matches 2 run return run function rvn:pact/pay_blood
    tag @s add rvn.ctr_soul
    scoreboard players set #len rvn.tmp 24000
    function rvn:pact/seal
""")
wfn("pact/refuse", f"""
    tag @s remove rvn.ctr_wait
    tellraw @s {C("rvn.terms.refused", "You refuse its terms. It turns away.", "Tu refuses ses termes. Il se détourne.", "dark_gray", italic=True)}
    tellraw @a[tag=rvn.pact_wait] {C("rvn.terms.refused_r", "Your terms were refused. You owe nothing.", "Tes termes ont été refusés. Tu ne dois rien.", "dark_gray")}
    tag @a remove rvn.pact_wait
""")
_pp = os.path.join(DP, "data", NS, "function", "pact", "order.mcfunction")
_p = open(_pp, encoding="utf-8").read()
_p = _p.replace("execute if entity @s[tag=rvn.ctr_wait] if score @s rvn.order matches 11 run function rvn:pact/pay_lvl",
                "execute if entity @s[tag=rvn.ctr_wait] if score @s rvn.order matches 11 run function rvn:pact/accept\n"
                "execute if entity @s[tag=rvn.ctr_wait] if score @s rvn.order matches 13 run function rvn:pact/refuse")
_p = _p.replace("execute if entity @s[tag=rvn.ctr_wait] if score @s rvn.order matches 12 run function rvn:pact/pay_blood\n", "")
open(_pp, "w", encoding="utf-8", newline="\n").write(_p)
# l'âme promise
_cp = os.path.join(DP, "data", NS, "function", "pact", "ctr_died.mcfunction")
_c = open(_cp, encoding="utf-8").read()
_c = _c.replace("execute as @a[tag=rvn.bound_c] run function rvn:souls/gain {n:25}",
                "execute unless entity @s[tag=rvn.ctr_soul] as @a[tag=rvn.bound_c] run function rvn:souls/gain {n:25}\n"
                "execute if entity @s[tag=rvn.ctr_soul] as @a[tag=rvn.bound_c] run function rvn:souls/gain {n:60}")
open(_cp, "w", encoding="utf-8", newline="\n").write(_c)
hook("pact/end", "tag @a remove rvn.ctr_soul")
hook("pact/lapse", "tag @a remove rvn.pact_wait")
prepend("altar/click", "execute if score @s rvn.menu matches 85..87 run return run function rvn:pact/terms")

# --------------------------------------------------------------------- les parchemins disent la nouvelle règle
for (k, en, fr) in [
    ("rvn.scroll.2.0", "The name cannot be spoken. It can only be carried.", "Le nom ne se dit pas. Il se porte."),
    ("rvn.scroll.2.1", "It gives its Mark to whom it pleases.", "Il donne son Empreinte à qui lui plaît."),
    ("rvn.scroll.3.0", "Give the Mark to the blue fire.", "Donne l'Empreinte au feu bleu."),
    ("rvn.scroll.5.0", "It lets its Marks fall among the living,", "Il laisse tomber ses Empreintes parmi les vivants,"),
    ("rvn.scroll.5.1", "and may burn its name, to make them lie.", "et peut brûler son nom, pour qu'elles mentent."),
]:
    L(k, en, fr)
for r, _, fs in os.walk(os.path.join(DP, "data", NS, "loot_table", "scrolls")):
    for f in fs:
        p = os.path.join(r, f)
        s = open(p, encoding="utf-8").read()
        s = s.replace("Write the name on paper, at the anvil.", "The name cannot be spoken. It can only be carried.")
        s = s.replace("A whispered name is only half a name.", "It gives its Mark to whom it pleases.")
        s = s.replace("Give the written name to the blue fire.", "Give the Mark to the blue fire.")
        s = s.replace("It whispers its own name to the living,", "It lets its Marks fall among the living,")
        s = s.replace("but only ever by halves. Listen.", "and may burn its name, to make them lie.")
        open(p, "w", encoding="utf-8", newline="\n").write(s)

hook("load", "\n".join(["scoreboard objectives add rvn.seal dummy", "scoreboard objectives add rvn.nlen dummy",
                        "scoreboard objectives add rvn.nhue dummy", "scoreboard objectives add rvn.pdem dummy"]))
