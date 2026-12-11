# ===========================================================================
# 4 undecies. L'éveil, les cinématiques, l'arrivée sûre, la Marée magique, les murmures-guides
# (exécuté DANS rvn_build.py, après rvn_realm.py et avant rvn_hud.py)
# ===========================================================================
# 1. ON COMMENCE MORTEL — l'origine choisie à l'écran est « Mortel » (rvn:mortal) : aucun pouvoir, une
#    vie normale. Le premier coup mortel ne tue pas : cinématique « Ton cœur s'arrête », puis la mort
#    le refuse, il devient Revenant (origin set) et se réveille dans les Confins. Le Revenant n'est plus
#    choisissable à l'écran (unchoosable) : on ne le devient qu'en mourant. Un seul par monde
#    (max_players = 1) : si la place est prise, le mortel meurt pour de bon.
# 2. LES CINÉMATIQUES — rvn.cinek = laquelle, rvn.cine = son tick. Pendant une cinématique, le joueur
#    est figé (vitesse et saut à 0 par modificateurs d'attribut) et invulnérable.
#      1 = éveil (au lieu de la mort) · 4 = arrivée dans les Confins (toute arrivée : éveil, défaite, Brèche)
#      3 = invoqué (arrivée au feu des âmes).
# 3. L'ARRIVÉE SÛRE — on n'arrive plus « dans » les Confins à y 35 (où le relief peut être plein) :
#    on apparaît haut dans le ciel, aveuglé, le parvis se bâtit, puis on est posé sur la place, face
#    à la flèche, pendant que la caméra tourne lentement. Et partout dans les Confins, si l'on se
#    retrouve pris dans la roche, on est remonté à la surface.
# 4. LA MARÉE (aura à 3 charges) fait des dégâts d'âme (type rvn:soul_tide) qui ignorent l'armure ET
#    les frames d'invulnérabilité (tags vanilla bypasses_armor + bypasses_cooldown) : 2 par seconde.
# 5. LES MURMURES — la première fois que quelque chose arrive, une seule ligne, en italique, qui
#    met sur la voie sans tout expliquer. Jamais deux fois.

# --------------------------------------------------------------------- 4. la Marée
wjson(f"data/{NS}/damage_type/soul_tide.json", {"message_id": "rvn.soul", "exhaustion": 0.0, "scaling": "never"})
for _t in ("bypasses_armor", "bypasses_cooldown", "witch_resistant_to"):
    wjson(f"data/minecraft/tags/damage_type/{_t}.json", {"replace": False, "values": [f"{NS}:soul_tide"]})
_tp = os.path.join(DP, "data", NS, "function", "tide", "tick.mcfunction")
_ts = open(_tp, encoding="utf-8").read()
_ts = _ts.replace("run damage @s 1 rvn:soul by", "run damage @s 2 rvn:soul_tide by")
open(_tp, "w", encoding="utf-8", newline="\n").write(_ts)

# --------------------------------------------------------------------- 1. l'origine « Mortel »
power("mortal_fate", {
    # Caché : l'écran des origines ne doit rien dévoiler (le Mortel a l'air d'une origine « pour rire »).
    "type": "apoli:multiple", "hidden": True,
    "fate": {"type": "apoli:prevent_death",
             "condition": {"type": "apoli:scoreboard", "objective": "rvn.fate", "comparison": "<", "compare_to": 1},
             "entity_action": cmd(f"function {NS}:awaken/start")},
    "tick": {"type": "apoli:action_over_time", "interval": 1,
             "entity_action": cmd(f"function {NS}:awaken/mortal_tick")},
})
# Deux « pouvoirs » de façade, sans effet : la page ressemble à n'importe quelle origine.
power("mortal_plain", {"type": "apoli:simple",
    "name": T("rvn.power.plain.name", "Perfectly Ordinary", "Parfaitement ordinaire"),
    "description": T("rvn.power.plain.desc", "No gifts. No curses. You eat, sleep and bleed like everybody else.",
                     "Aucun don. Aucune malédiction. Tu manges, tu dors et tu saignes comme tout le monde.")})
power("mortal_tale", {"type": "apoli:simple",
    "name": T("rvn.power.tale.name", "Nothing to See Here", "Rien à voir ici"),
    "description": T("rvn.power.tale.desc", "This origin does nothing. Really. Pick it if you like a challenge.",
                     "Cette origine ne fait rien. Vraiment. Prends-la si tu aimes les défis.")})
wjson(f"data/{NS}/origins/mortal.json", {
    "name": dict(T("rvn.origin.mortal", "Mortal", "Mortel"), color="#D8D2C4"),
    "description": dict(T("rvn.origin.mortal.d",
        "Just a human. No powers, no weaknesses, no surprises.\n\nPeople live, people die. That is how it goes.\n\nUsually.",
        "Juste un humain. Pas de pouvoirs, pas de faiblesses, pas de surprises.\n\nOn vit, on meurt. C'est comme ça.\n\nD'habitude."), color="#B8B2A6"),
    "icon": {"id": "minecraft:bread"}, "order": 199, "impact": 0,
    "powers": [f"{NS}:mortal_plain", f"{NS}:mortal_tale", f"{NS}:mortal_fate"]})
wjson("data/origins/origin_layers/origin.json", {"replace": False, "origins": [f"{NS}:mortal", f"{NS}:revenant"]})
_op = os.path.join(DP, "data", NS, "origins", "revenant.json")
_o = json.load(open(_op, encoding="utf-8"))
_o["unchoosable"] = True
wjson(f"data/{NS}/origins/revenant.json", _o)

wfn("awaken/mortal_tick", """
    # rvn:awaken/mortal_tick — chaque tick, pour un Mortel : seulement s'il est en pleine cinématique d'éveil.
    execute if score @s rvn.cinek matches 1.. run function rvn:cine/tick
""")
wfn("awaken/start", """
    # rvn:awaken/start — un coup mortel sur un Mortel. La mort hésite.
    scoreboard players set @s rvn.fate 1
    function rvn:cine/freeze
    effect give @s minecraft:instant_health 1 4 true
    scoreboard players set @s rvn.cinek 1
    scoreboard players set @s rvn.cine 0
""")
wfn("awaken/turn", """
    # rvn:awaken/turn — la mort le refuse : il devient Revenant (si la place est libre).
    tag @s add rvn.awakening
    execute store success score #ok rvn.tmp run origin set @s origins:origin rvn:revenant
    execute if score #ok rvn.tmp matches 0 run return run function rvn:awaken/refused
    function rvn:veil/to_domain
""")
wfn("awaken/refused", """
    # rvn:awaken/refused — un autre porte déjà ce nom dans ce monde : la mort reprend son dû.
    tag @s remove rvn.awakening
    scoreboard players set @s rvn.cinek 0
    function rvn:cine/unfreeze
    tellraw @s {"translate":"rvn.msg.refused","fallback":"Something else already walks the Ashen Reach. Death takes you after all.","color":"dark_gray","italic":true}
    kill @s
""")
L("rvn.msg.refused", "Something else already walks the Ashen Reach. Death takes you after all.",
  "Une autre chose arpente déjà les Confins. La mort te prend, finalement.")

# --------------------------------------------------------------------- 2. les cinématiques
wfn("cine/freeze", """
    tag @s add rvn.frozen
    attribute @s minecraft:generic.movement_speed modifier add rvn:cine -1 add_multiplied_total
    attribute @s minecraft:generic.jump_strength modifier add rvn:cine -1 add_multiplied_total
    effect give @s minecraft:resistance 6 4 true
""")
wfn("cine/unfreeze", """
    tag @s remove rvn.frozen
    attribute @s minecraft:generic.movement_speed modifier remove rvn:cine
    attribute @s minecraft:generic.jump_strength modifier remove rvn:cine
""")
wfn("cine/tick", """
    # rvn:cine/tick — un tick de la cinématique en cours.
    scoreboard players add @s rvn.cine 1
    execute if score @s rvn.cinek matches 1 run return run function rvn:cine/k1
    execute if score @s rvn.cinek matches 3 run return run function rvn:cine/k3
    execute if score @s rvn.cinek matches 4 run return run function rvn:cine/k4
""")
L("rvn.cine.stop", "Your heart stops.", "Ton cœur s'arrête.")
L("rvn.cine.hold", "...but something will not let you go.", "...mais quelque chose refuse de te lâcher.")
L("rvn.cine.reach", "THE ASHEN REACH", "LES CONFINS")
L("rvn.cine.reach_s", "Where the refused wait.", "Là où attendent les refusés.")
L("rvn.cine.awake", "REVENANT", "REVENANT")
L("rvn.cine.awake_s", "Death would not have you.", "La mort n'a pas voulu de toi.")
L("rvn.cine.called", "SUMMONED", "INVOQUÉ")
wfn("cine/k1", """
    # Éveil (3 s) : le cœur s'arrête, le monde s'éteint, on est arraché.
    execute if score @s rvn.cine matches 1 run effect give @s minecraft:darkness 6 0 true
    execute if score @s rvn.cine matches 1 run effect give @s minecraft:slowness 4 6 true
    execute if score @s rvn.cine matches 1 run title @s times 10 40 10
    execute if score @s rvn.cine matches 1 run title @s title ""
    execute if score @s rvn.cine matches 1 run title @s subtitle {"translate":"rvn.cine.stop","color":"gray","italic":true}
    execute if score @s rvn.cine matches 1 run playsound minecraft:entity.warden.heartbeat player @s ~ ~ ~ 1 0.7
    execute if score @s rvn.cine matches 12 run playsound minecraft:entity.warden.heartbeat player @s ~ ~ ~ 0.8 0.6
    execute if score @s rvn.cine matches 26 run playsound minecraft:entity.warden.heartbeat player @s ~ ~ ~ 0.5 0.5
    execute if score @s rvn.cine matches 30 run title @s subtitle {"translate":"rvn.cine.hold","color":"dark_aqua","italic":true}
    execute if score @s rvn.cine matches 30 run title @s title ""
    execute if score @s rvn.cine matches 30..55 at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.4 0.8 0.4 0.02 4
    execute if score @s rvn.cine matches 45 run playsound minecraft:block.chain.break player @s ~ ~ ~ 1 0.5
    execute if score @s rvn.cine matches 45 run effect give @s minecraft:blindness 3 0 true
    execute if score @s rvn.cine matches 50 run playsound minecraft:entity.allay.death player @s ~ ~ ~ 1 0.4
    execute if score @s rvn.cine matches 60 run function rvn:awaken/turn
""")
wfn("cine/k4", """
    # Arrivée dans les Confins (4 s) : aveuglé dans le ciel, le parvis se bâtit, on est posé, la caméra tourne.
    execute if score @s rvn.cine matches 1 run effect give @s minecraft:blindness 2 0 true
    execute if score @s rvn.cine matches 1 run effect give @s minecraft:slow_falling 2 0 true
    execute if score @s rvn.cine matches 10 unless entity @s[tag=rvn.altar_built] run function rvn:domain/build {w:"altar"}
    execute if score @s rvn.cine matches 14 run function rvn:reach/land
    execute if score @s rvn.cine matches 15 run title @s times 15 50 20
    execute if score @s rvn.cine matches 15 unless entity @s[tag=rvn.awakening] run title @s title {"translate":"rvn.cine.reach","color":"#9FE8DE"}
    execute if score @s rvn.cine matches 15 unless entity @s[tag=rvn.awakening] run title @s subtitle {"translate":"rvn.cine.reach_s","color":"gray","italic":true}
    execute if score @s rvn.cine matches 15 if entity @s[tag=rvn.awakening] run title @s title {"translate":"rvn.cine.awake","color":"#9FE8DE","bold":true}
    execute if score @s rvn.cine matches 15 if entity @s[tag=rvn.awakening] run title @s subtitle {"translate":"rvn.cine.awake_s","color":"gray","italic":true}
    execute if score @s rvn.cine matches 15 run playsound minecraft:block.respawn_anchor.set_spawn player @s ~ ~ ~ 1 0.5
    execute if score @s rvn.cine matches 15..74 run tp @s ~ ~ ~ ~1 ~-0.4
    execute if score @s rvn.cine matches 15..60 at @s run particle minecraft:soul_fire_flame ~ ~1 ~ 1.6 1.2 1.6 0 2
    execute if score @s rvn.cine matches 40 at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.6 1 0.6 0.08 50
    execute if score @s rvn.cine matches 40 run playsound minecraft:entity.warden.emerge player @s ~ ~ ~ 0.6 1.2
    execute if score @s rvn.cine matches 80 run function rvn:cine/end4
""")
wfn("cine/end4", """
    scoreboard players set @s rvn.cinek 0
    function rvn:cine/unfreeze
    execute if entity @s[tag=rvn.awakening] run function rvn:awaken/done
""")
wfn("awaken/done", """
    tag @s remove rvn.awakening
    function rvn:origin/welcome_now
    advancement grant @s only rvn:revenant/awakened
""")
wjson(f"data/{NS}/advancement/revenant/awakened.json", {
    "parent": f"{NS}:revenant/root",
    "display": {"icon": {"id": "minecraft:soul_lantern"},
                "title": T("rvn.adv.awakened.t", "Refused", "Refusé"),
                "description": dict(T("rvn.adv.awakened.d", "Die, and find that death will not have you.",
                                      "Mourir, et découvrir que la mort ne veut pas de toi."), color="#E8E1CF"),
                "frame": "challenge", "show_toast": True, "announce_to_chat": True, "hidden": True},
    "criteria": {"granted": {"trigger": "minecraft:impossible"}}})
wfn("cine/k3", """
    # Invoqué (1,5 s) : on surgit du feu.
    execute if score @s rvn.cine matches 1 run title @s times 5 30 15
    execute if score @s rvn.cine matches 1 run title @s title {"translate":"rvn.cine.called","color":"#9FE8DE","bold":true}
    execute if score @s rvn.cine matches 1..20 at @s run particle minecraft:soul_fire_flame ~ ~0.2 ~ 0.5 0.1 0.5 0.06 6
    execute if score @s rvn.cine matches 1..20 at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.9 0.3 0.04 3
    execute if score @s rvn.cine matches 30 run scoreboard players set @s rvn.cinek 0
""")
hook("call/answer", "scoreboard players set @s rvn.cinek 3\nscoreboard players set @s rvn.cine 0")
hook("npc/answer", "scoreboard players set @s rvn.cinek 3\nscoreboard players set @s rvn.cine 0")

# l'accueil (le nom d'esprit) attend la fin de la cinématique d'éveil
_wp = os.path.join(DP, "data", NS, "function", "origin", "welcome.mcfunction")
_w = open(_wp, encoding="utf-8").read()
wfn("origin/welcome_now", _w)
open(_wp, "w", encoding="utf-8", newline="\n").write(
    "# rvn:origin/welcome — pendant l'éveil, l'accueil est dit à la fin de la cinématique (rvn:awaken/done).\n"
    "execute if entity @s[tag=rvn.awakening] run return 0\nfunction rvn:origin/welcome_now\n")

# --------------------------------------------------------------------- 3. l'arrivée sûre
wfn("veil/to_domain_m", """
    # rvn:veil/to_domain_m {x} — on apparaît haut au-dessus du parvis ; rvn:cine/k4 nous pose ensuite.
    $execute in rvn:ashen_reach run tp @s $(x).5 150 4.5 120 0
    function rvn:cine/freeze
    scoreboard players set @s rvn.cinek 4
    scoreboard players set @s rvn.cine 0
""")
wfn("reach/land", """
    # rvn:reach/land — posé sur le parvis, face à la flèche (nord-ouest, la caméra tournera vers elle).
    execute store result storage rvn:tmp dom.x int 4096 run scoreboard players get @s rvn.id
    function rvn:reach/land_m with storage rvn:tmp dom
""")
wfn("reach/land_m", """
    $execute in rvn:ashen_reach run tp @s $(x).5 35 6.5 120 10
""")
wfn("reach/unstuck", """
    # rvn:reach/unstuck — pris dans la roche des Confins : remonté à la surface.
    spreadplayers ~ ~ 0 1 false @s
    title @s actionbar {"translate":"rvn.msg.unstuck","fallback":"The Reach pushes you back to the surface.","color":"dark_gray"}
""")
L("rvn.msg.unstuck", "The Reach pushes you back to the surface.", "Les Confins te repoussent à la surface.")
wjson(f"data/{NS}/tags/block/passable.json", {"values": ["#minecraft:replaceable", "#minecraft:wall_post_override",
       "minecraft:soul_lantern", "minecraft:lantern", "minecraft:soul_campfire", "minecraft:light", "#minecraft:slabs",
       "#minecraft:stairs", "#minecraft:walls", "#minecraft:fences", "minecraft:chain", "#minecraft:trapdoors", "#minecraft:doors"]})

# --------------------------------------------------------------------- 5. les murmures (une fois chacun)
HINTS = [
    ("reach", "execute if dimension rvn:ashen_reach",
     "The deepslate at the heart of the plaza is warm. Touch it.",
     "La deepslate au cœur du parvis est tiède. Touche-la."),
    ("shade", "execute unless dimension rvn:ashen_reach if score @s rvn.vessel matches 0",
     "Without iron around you, you are only mist. And mist does not last.",
     "Sans fer autour de toi, tu n'es que brume. Et la brume ne dure pas."),
    ("fade", "execute if score @s rvn.anchor matches ..1000",
     "You are coming apart. Iron holds you together. The Reach mends you.",
     "Tu te défais. Le fer te tient ensemble. Les Confins te réparent."),
    ("souls", "execute if score @s rvn.souls matches 1..",
     "Something clings to you now. What you carry, you can lose. What you lay on the Altar, you keep.",
     "Quelque chose s'accroche à toi. Ce que tu portes, tu peux le perdre. Ce que tu poses sur l'Autel, tu le gardes."),
    ("sun", "execute if entity @s[tag=rvn.sun] if score @s rvn.vessel matches ..3",
     "The sun eats at what the iron does not cover.",
     "Le soleil ronge ce que le fer ne couvre pas."),
    ("dark", "execute if score @s rvn.sight matches 1.. unless dimension rvn:ashen_reach",
     "In the dark, the living glow. You can see them. They cannot see you seeing.",
     "Dans le noir, les vivants luisent. Tu les vois. Eux ne te voient pas les voir."),
    ("emp2", "execute if score @s rvn.emp matches 2..",
     "Your Dominion grows. Some doors that were closed are not anymore.",
     "Ton Emprise grandit. Certaines portes fermées ne le sont plus."),
]
L("rvn.hint.prefix", "a whisper", "un murmure")
hl = ["    # rvn:hint/tick — toutes les secondes : chaque murmure ne se dit qu'une fois (tag rvn.h_<id>)."]
for (k, cond, en, fr) in HINTS:
    L(f"rvn.hint.{k}", en, fr)
    hl.append(f'    {cond} unless entity @s[tag=rvn.h_{k}] run tellraw @s ["",{{"text":"  ✦ ","color":"#2E8A8A"}},{{"translate":"rvn.hint.{k}","fallback":{json.dumps(en)},"color":"#8FB8B4","italic":true}}]')
    hl.append(f"    {cond} unless entity @s[tag=rvn.h_{k}] run tag @s add rvn.h_{k}")
wfn("hint/tick", "\n".join(hl))

wfn("debug/mortal", """
    # rvn:debug/mortal — redevenir Mortel (pour rejouer l'éveil : il suffit ensuite de mourir).
    scoreboard players set @s rvn.fate 0
    origin set @s origins:origin rvn:mortal
""")

# --------------------------------------------------------------------- branchements
hook("load", "\n".join(["scoreboard objectives add rvn.cine dummy", "scoreboard objectives add rvn.cinek dummy",
                        "scoreboard objectives add rvn.fate dummy"]))
hook("tick/player", "\n".join([
    "execute if score @s rvn.cinek matches 1.. run function rvn:cine/tick",
    "execute if score @s rvn.cinek matches 0 if entity @s[tag=rvn.frozen] run function rvn:cine/unfreeze",
    "execute store result score #h rvn.tmp run time query gametime",
    "scoreboard players set #h20 rvn.tmp 20",
    "scoreboard players operation #h rvn.tmp %= #h20 rvn.tmp",
    "execute if score #h rvn.tmp matches 0 if score @s rvn.cinek matches 0 run function rvn:hint/tick",
    "execute if score #h rvn.tmp matches 0 if score @s rvn.cinek matches 0 if dimension rvn:ashen_reach unless block ~ ~ ~ #rvn:passable unless block ~ ~1 ~ #rvn:passable run function rvn:reach/unstuck",
]))
hook("origin/added", "scoreboard players add @s rvn.cinek 0")
hook("debug", 'tellraw @s ["",{"text":"Awakening ","color":"#E8E1CF"},{"text":"[Become Mortal]","color":"gray","clickEvent":{"action":"run_command","value":"/function rvn:debug/mortal"}}," ",{"text":"[Replay arrival]","color":"dark_aqua","clickEvent":{"action":"run_command","value":"/function rvn:veil/to_domain"}}," ",{"text":"[Reset whispers]","color":"gray","clickEvent":{"action":"run_command","value":"/tag @s remove rvn.h_reach"}}]')
