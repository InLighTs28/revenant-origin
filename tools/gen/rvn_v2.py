# ===========================================================================
# 4 bis. v2 — Échos, Lever, Légion, Voies (inséré par rvn_build.py avant les langues)
# ===========================================================================
# Ce fichier est exécuté DANS rvn_build.py (exec) : il partage ses fonctions T, L, wjson, wfn, power...

# --- Classes d'ombres : quelle espèce donne quelle ombre -------------------------
CLASSES = {
    1: ("soldier", "Soldier", "Soldat"),
    2: ("tracker", "Tracker", "Traqueur"),
    3: ("colossus", "Colossus", "Colosse"),
    4: ("crowned", "The Ash-Crowned", "Le Couronné de cendres"),   # Wither
    5: ("deafened", "The Deaf Echo", "L'Écho sourd"),              # Warden
    6: ("tide", "The Dead Tide", "La Marée morte"),                # Gardien ancien
    7: ("wings", "Wings of the Void", "Ailes du néant"),           # Dragon
}
LEGEND_OF = {4: "wither", 5: "warden", 6: "elder_guardian", 7: "ender_dragon"}
MODEL_OF = {1: "soldier", 2: "tracker", 3: "colossus", 4: "legend", 5: "legend", 6: "legend", 7: "legend"}
wjson(f"data/{NS}/tags/entity_type/class_soldier.json", {"values": [f"minecraft:{e}" for e in (
    "zombie", "husk", "drowned", "zombie_villager", "skeleton", "stray", "bogged", "wither_skeleton",
    "piglin", "piglin_brute", "zombified_piglin", "pillager", "vindicator", "evoker", "illusioner", "witch")]})
wjson(f"data/{NS}/tags/entity_type/class_tracker.json", {"values": [f"minecraft:{e}" for e in (
    "spider", "cave_spider", "enderman", "wolf", "fox", "phantom", "blaze", "breeze", "creeper", "vex")]})
wjson(f"data/{NS}/tags/entity_type/class_colossus.json", {"values": [f"minecraft:{e}" for e in (
    "iron_golem", "ravager", "hoglin", "zoglin", "polar_bear", "magma_cube", "slime", "ghast", "sniffer")]})
for c, (k, en, fr) in CLASSES.items():
    L(f"rvn.shadow.{k}", en, fr)

# --- Prédicats (conditions vanilla réutilisables dans les fonctions) ---------------
wjson(f"data/{NS}/predicate/soul_valley.json", {"condition": "minecraft:location_check",
                                                "predicate": {"biomes": "minecraft:soul_sand_valley"}})
wjson(f"data/{NS}/predicate/night.json", {"condition": "minecraft:time_check", "period": 24000,
                                          "value": {"min": 13000, "max": 23000}})
wjson(f"data/{NS}/predicate/daylight.json", {"condition": "minecraft:all_of", "terms": [
    {"condition": "minecraft:time_check", "period": 24000, "value": {"min": 0, "max": 12500}},
    {"condition": "minecraft:location_check", "predicate": {"can_see_sky": True}},
    {"condition": "minecraft:location_check", "predicate": {"dimension": "minecraft:overworld"}}]})

# --- Les échos ------------------------------------------------------------------------
echo_class = "\n".join(
    [f"    execute if entity @s[type=#rvn:class_{CLASSES[c][0]}] run scoreboard players set #c rvn.tmp {c}" for c in (1, 2, 3)] +
    [f"    execute if entity @s[type=minecraft:{LEGEND_OF[c]}] unless score #l{c} rvn.world matches 1 run scoreboard players set #c rvn.tmp {c}" for c in (4, 5, 6, 7)])
wfn("echo/spawn", f"""
    # rvn:echo/spawn — en tant que la VICTIME, à sa position (pouvoir rvn:souls, entrée « echo »).
    # #k = id du Revenant tueur (posé juste avant par l'acteur). On décide la classe d'ombre.
    scoreboard players set #c rvn.tmp 0
{echo_class}
    # Pas de classe (un mouton, un villageois...) : pas d'écho. Les animaux n'ont pas d'ombre digne d'une Légion.
    execute if score #c rvn.tmp matches 0 run return 0
    summon minecraft:marker ~ ~1 ~ {{Tags:["rvn.echo","rvn.enew"]}}
    scoreboard players operation @e[type=minecraft:marker,tag=rvn.enew] rvn.ecls = #c rvn.tmp
    scoreboard players operation @e[type=minecraft:marker,tag=rvn.enew] rvn.eown = #k rvn.tmp
    scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.et 120
    scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.etry 3
    # Près d'un catalyseur de sculk, l'écho dure deux fois plus longtemps (le sculk se nourrit des morts).
    execute if block ~ ~-1 ~ minecraft:sculk_catalyst run scoreboard players set @e[type=minecraft:marker,tag=rvn.enew] rvn.et 240
    tag @e[type=minecraft:marker,tag=rvn.enew] remove rvn.enew
""")
wfn("echo/tick", """
    # rvn:echo/tick — en tant que chaque écho, chaque tick : il flotte, puis se disperse.
    scoreboard players remove @s rvn.et 1
    particle minecraft:soul_fire_flame ~ ~ ~ 0.12 0.35 0.12 0.005 1
    execute if score @s rvn.ecls matches 4.. run particle minecraft:sculk_soul ~ ~0.3 ~ 0.3 0.5 0.3 0.01 2
    execute if score @s rvn.et matches ..0 run kill @s
""")

# --- Lever (même touche que l'Étreinte, quand un écho est proche) ----------------------
power("arise", {
    "type": "apoli:active_self",
    "name": T("rvn.power.arise.name", "§5Rise", "§5Relève-toi"),
    "description": T("rvn.power.arise.desc",
        "§7When you kill a creature, its §5echo§7 floats for 6 s. §f[Ternary]§7 near an echo: spend souls to try and §5raise its shadow§7 into your Legion. 3 tries per echo. Stronger creatures cost more and resist more.",
        "§7Quand tu tues une créature, son §5écho§7 flotte 6 s. §f[Active 3]§7 près d'un écho : dépense des âmes pour tenter de §5lever son ombre§7 dans ta Légion. 3 essais par écho. Plus la créature est forte, plus c'est cher et difficile."),
    "badges": [badge("rvn.badge.arise",
        "§5§lRISE\n§fSoldier §8→ §73 souls, 70 %\n§fTracker §8→ §74 souls, 60 %\n§fColossus §8→ §78 souls, 40 %\n§fLegendary §8→ §730 souls, 25 %, once per world\n§f+5 % §7per Dominion tier, §f+10 % §7in a soul sand valley\n§8Animals and villagers leave no echo.",
        "§5§lRELÈVE-TOI\n§fSoldat §8→ §73 âmes, 70 %\n§fTraqueur §8→ §74 âmes, 60 %\n§fColosse §8→ §78 âmes, 40 %\n§fLégendaire §8→ §730 âmes, 25 %, une fois par monde\n§f+5 % §7par palier d'Emprise, §f+10 % §7dans une vallée des âmes\n§8Les animaux et les villageois ne laissent pas d'écho.", "ultimate")],
    "key": key("ternary"), "cooldown": 10,
    "hud_render": {"should_render": False},
    "condition": AND(NOT_SNEAK(), ECHO_NEAR()),
    "entity_action": cmd(f"function {NS}:legion/arise"),
})

COST = {1: 3, 2: 4, 3: 8, 4: 30, 5: 30, 6: 30, 7: 30}
CHANCE = {1: 70, 2: 60, 3: 40, 4: 25, 5: 25, 6: 25, 7: 25}
wfn("legion/arise", "\n".join([
    "    # rvn:legion/arise — touche Active 3 près d'un écho. Choisit MON écho le plus proche.",
    "    scoreboard players operation #me rvn.tmp = @s rvn.id",
    "    execute as @e[type=minecraft:marker,tag=rvn.echo,distance=..6] if score @s rvn.eown = #me rvn.tmp run tag @s add rvn.emine",
    "    tag @e[type=minecraft:marker,tag=rvn.emine,sort=nearest,limit=1] add rvn.esel",
    "    tag @e[type=minecraft:marker,tag=rvn.emine] remove rvn.emine",
    "    execute unless entity @e[tag=rvn.esel] run return run title @s actionbar {\"translate\":\"rvn.msg.no_echo\",\"fallback\":\"This echo is not yours.\",\"color\":\"dark_gray\"}",
    "    # Place dans l'Ossuaire ?",
    "    function rvn:legion/count",
    "    execute if score #oss rvn.tmp >= #cap rvn.tmp run tag @e[tag=rvn.esel] remove rvn.esel",
    "    execute if score #oss rvn.tmp >= #cap rvn.tmp run return run title @s actionbar {\"translate\":\"rvn.msg.oss_full\",\"fallback\":\"Your Ossuary is full.\",\"color\":\"dark_purple\"}",
    "    # Coût et chance selon la classe.",
    "    execute store result score #c rvn.tmp run scoreboard players get @e[tag=rvn.esel,limit=1] rvn.ecls",
] + [f"    execute if score #c rvn.tmp matches {c} run scoreboard players set #cost rvn.tmp {COST[c]}" for c in COST]
  + [f"    execute if score #c rvn.tmp matches {c} run scoreboard players set #ch rvn.tmp {CHANCE[c]}" for c in CHANCE] + [
    "    execute if score @s rvn.souls < #cost rvn.tmp run tag @e[tag=rvn.esel] remove rvn.esel",
    "    execute if score @s rvn.souls < #cost rvn.tmp run return run title @s actionbar {\"translate\":\"rvn.msg.arise_poor\",\"fallback\":\"Not enough carried souls to raise this shadow.\",\"color\":\"dark_gray\"}",
    "    scoreboard players operation @s rvn.souls -= #cost rvn.tmp",
    "    scoreboard players operation #b rvn.tmp = @s rvn.emp",
    "    scoreboard players set #5 rvn.tmp 5",
    "    scoreboard players operation #b rvn.tmp *= #5 rvn.tmp",
    "    scoreboard players operation #ch rvn.tmp += #b rvn.tmp",
    "    execute if predicate rvn:soul_valley run scoreboard players add #ch rvn.tmp 10",
    "    execute if entity @s[tag=rvn.p_call] run scoreboard players add #ch rvn.tmp 15",
    "    # Le jet : un nombre de 0 à 99 ; réussite s'il est sous la chance.",
    "    execute store result score #r rvn.tmp run random value 0..99",
    "    execute if score #r rvn.tmp < #ch rvn.tmp run return run function rvn:legion/arise_ok",
    "    function rvn:legion/arise_fail",
]))
legend_ok = "\n".join(
    f"    execute if score #c rvn.tmp matches {c} run scoreboard players set #l{c} rvn.world 1\n"
    f"    execute if score #c rvn.tmp matches {c} run tag @s add rvn.l{c}\n"
    f"    execute if score #c rvn.tmp matches {c} run scoreboard players add @s rvn.sppend 1"
    for c in (4, 5, 6, 7))
wfn("legion/arise_ok", f"""
    # rvn:legion/arise_ok — l'ombre se relève et rejoint l'Ossuaire.
    execute if score #c rvn.tmp matches 1 run scoreboard players add @s rvn.o1 1
    execute if score #c rvn.tmp matches 2 run scoreboard players add @s rvn.o2 1
    execute if score #c rvn.tmp matches 3 run scoreboard players add @s rvn.o3 1
    # Légendaire : une seule fois par monde (#l<c> rvn.world), et +1 point de Voie.
{legend_ok}
    execute at @e[tag=rvn.esel] run particle minecraft:sculk_soul ~ ~ ~ 0.4 0.8 0.4 0.05 40 force
    execute at @e[tag=rvn.esel] run particle minecraft:reverse_portal ~ ~ ~ 0.3 0.6 0.3 0.1 30 force
    playsound minecraft:entity.warden.emerge player @a ~ ~ ~ 0.5 1.6
    title @s actionbar {{"translate":"rvn.msg.arise","fallback":"Rise.","color":"dark_purple","bold":true}}
    kill @e[tag=rvn.esel]
""")
wfn("legion/arise_fail", """
    # rvn:legion/arise_fail — l'ombre résiste. Au 3e échec, l'écho se disperse.
    scoreboard players remove @e[tag=rvn.esel] rvn.etry 1
    execute at @e[tag=rvn.esel] run particle minecraft:smoke ~ ~ ~ 0.2 0.4 0.2 0.02 12
    playsound minecraft:particle.soul_escape player @a ~ ~ ~ 1 0.4
    execute if score @e[tag=rvn.esel,limit=1] rvn.etry matches ..0 run title @s actionbar {"translate":"rvn.msg.echo_gone","fallback":"The shadow tears itself apart.","color":"dark_gray"}
    execute unless score @e[tag=rvn.esel,limit=1] rvn.etry matches ..0 run title @s actionbar {"translate":"rvn.msg.resist","fallback":"The shadow resists...","color":"gray"}
    execute if score @e[tag=rvn.esel,limit=1] rvn.etry matches ..0 run kill @e[tag=rvn.esel]
    tag @e[tag=rvn.esel] remove rvn.esel
""")
for k, en, fr in [("no_echo", "This echo is not yours.", "Cet écho n'est pas à toi."),
                  ("oss_full", "Your Ossuary is full.", "Ton Ossuaire est plein."),
                  ("arise_poor", "Not enough carried souls to raise this shadow.", "Pas assez d'âmes portées pour lever cette ombre."),
                  ("arise", "Rise.", "Relève-toi."),
                  ("echo_gone", "The shadow tears itself apart.", "L'ombre se déchire."),
                  ("resist", "The shadow resists...", "L'ombre résiste..."),
                  ("stale", "These souls are thin and worn. Hunt elsewhere.", "Ces âmes sont minces et usées. Chasse ailleurs.")]:
    L(f"rvn.msg.{k}", en, fr)

wfn("legion/count", """
    # rvn:legion/count — #oss = ombres dans l'Ossuaire, #cap = places (3 + Emprise, +4 avec « Ossuaire profond »).
    scoreboard players operation #oss rvn.tmp = @s rvn.o1
    scoreboard players operation #oss rvn.tmp += @s rvn.o2
    scoreboard players operation #oss rvn.tmp += @s rvn.o3
    execute if entity @s[tag=rvn.l4] run scoreboard players add #oss rvn.tmp 1
    execute if entity @s[tag=rvn.l5] run scoreboard players add #oss rvn.tmp 1
    execute if entity @s[tag=rvn.l6] run scoreboard players add #oss rvn.tmp 1
    execute if entity @s[tag=rvn.l7] run scoreboard players add #oss rvn.tmp 1
    scoreboard players operation #cap rvn.tmp = @s rvn.emp
    scoreboard players add #cap rvn.tmp 3
    execute if entity @s[tag=rvn.p_ossuary] run scoreboard players add #cap rvn.tmp 4
    # #act = ombres actives en même temps : 1, +1 aux paliers 2 et 4, +1 « Légion élargie », +1 « Monarque » (max 4).
    scoreboard players set #act rvn.tmp 1
    execute if score @s rvn.emp matches 2.. run scoreboard players add #act rvn.tmp 1
    execute if score @s rvn.emp matches 4.. run scoreboard players add #act rvn.tmp 1
    execute if entity @s[tag=rvn.p_legion] run scoreboard players add #act rvn.tmp 1
    execute if entity @s[tag=rvn.p_monarch] run scoreboard players add #act rvn.tmp 1
    # Serments : le Nécromant +1, le Tyran n'en garde qu'une.
    execute if entity @s[tag=rvn.c_shadow] run scoreboard players add #act rvn.tmp 1
    execute if score #act rvn.tmp matches 6.. run scoreboard players set #act rvn.tmp 5
    execute if entity @s[tag=rvn.c_iron] run scoreboard players set #act rvn.tmp 1
""")

# --- Légion : appeler / renvoyer -------------------------------------------------------
power("legion", {
    "type": "apoli:active_self",
    "name": T("rvn.power.legion.name", "§5Legion", "§5Légion"),
    "description": T("rvn.power.legion.desc",
        "§7§f[Sneak + Ternary]§7 Call your shadows from the Ossuary, or send them back. §f1 active§7 at first, up to §f4§7. Each costs §f1 carried soul§7 every 10 s. §cThey dissolve in daylight.§7 A fallen shadow is not lost: it returns to the Ossuary.",
        "§7§f[Accroupi + Active 3]§7 Appelle tes ombres depuis l'Ossuaire, ou renvoie-les. §f1 active§7 au début, jusqu'à §f4§7. Chacune coûte §f1 âme portée§7 toutes les 10 s. §cElles se dissipent en plein jour.§7 Une ombre tombée n'est pas perdue : elle retourne à l'Ossuaire."),
    "badges": [badge("rvn.badge.legion",
        "§5§lLEGION\n§fActive shadows §8→ §71, +1 at Dominion 2 and 4, +1 per node or oath (max 5)\n§fOssuary §8→ §73 + Dominion places\n§fUpkeep §8→ §71 soul / shadow / 10 s\n§fDaylight §8→ §cshadows dissolve\n§fOrder §8→ §7legendaries first, then the strongest",
        "§5§lLÉGION\n§fOmbres actives §8→ §71, +1 aux paliers 2 et 4, +1 par nœud ou serment (max 5)\n§fOssuaire §8→ §73 + Emprise places\n§fEntretien §8→ §71 âme / ombre / 10 s\n§fPlein jour §8→ §cles ombres se dissipent\n§fOrdre §8→ §7légendaires d'abord, puis les plus fortes", "active")],
    "key": key("ternary"), "cooldown": 40,
    "hud_render": {"should_render": False},
    "condition": SNEAK(),
    "entity_action": cmd(f"function {NS}:legion/toggle"),
})
wfn("legion/toggle", """
    # rvn:legion/toggle — s'il y a des ombres à moi : on les renvoie. Sinon : on prépare l'appel.
    scoreboard players operation #me rvn.tmp = @s rvn.id
    scoreboard players set #n rvn.tmp 0
    execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run scoreboard players add #n rvn.tmp 1
    execute if score #n rvn.tmp matches 1.. run return run function rvn:legion/dismiss
    execute if predicate rvn:daylight unless entity @s[tag=rvn.p_dusk] run return run title @s actionbar {"translate":"rvn.msg.sun","fallback":"The sun would scatter your shadows.","color":"gold"}
    function rvn:legion/count
    execute if score #oss rvn.tmp matches 0 run return run title @s actionbar {"translate":"rvn.msg.oss_empty","fallback":"Your Ossuary is empty. Raise shadows first.","color":"dark_gray"}
    # La file d'attente : légendaires, puis colosses, traqueurs, soldats, jusqu'à #act ombres.
    # Le pouvoir rvn:legion_spawner lit ces scores et fait apparaître les clones (une action Apoli ne
    # peut pas être lancée depuis une fonction : on passe donc par des scores « file d'attente »).
    scoreboard players set @s rvn.q4 0
    scoreboard players set @s rvn.q5 0
    scoreboard players set @s rvn.q6 0
    scoreboard players set @s rvn.q7 0
    scoreboard players set @s rvn.q1 0
    scoreboard players set @s rvn.q2 0
    scoreboard players set @s rvn.q3 0
    function rvn:legion/plan
    playsound minecraft:entity.warden.dig player @a ~ ~ ~ 0.6 1.4
""")
plan = ["    # rvn:legion/plan — remplit la file selon l'Ossuaire et le nombre d'ombres actives (#act)."]
for c in (4, 5, 6, 7):
    plan += [f"    execute if score #act rvn.tmp matches 1.. if entity @s[tag=rvn.l{c}] run scoreboard players set @s rvn.q{c} 1",
             f"    execute if score #act rvn.tmp matches 1.. if entity @s[tag=rvn.l{c}] run scoreboard players remove #act rvn.tmp 1"]
for c in (3, 2, 1):
    plan += [f"    scoreboard players operation #h rvn.tmp = @s rvn.o{c}",
             f"    execute if score #h rvn.tmp > #act rvn.tmp run scoreboard players operation #h rvn.tmp = #act rvn.tmp",
             f"    scoreboard players operation @s rvn.q{c} = #h rvn.tmp",
             f"    scoreboard players operation #act rvn.tmp -= #h rvn.tmp"]
wfn("legion/plan", "\n".join(plan))
L("rvn.msg.sun", "The sun would scatter your shadows.", "Le soleil disperserait tes ombres.")
L("rvn.msg.oss_empty", "Your Ossuary is empty. Raise shadows first.", "Ton Ossuaire est vide. Lève d'abord des ombres.")

# Le « spawner » : une entrée par classe. Condition = il reste une ombre de cette classe dans la file.
def clone(c):
    k = CLASSES[c][0]
    return {"type": "apoli:summon_clone",
            "wide_texture": f"{NS}:textures/entity/shadow/{k}.png",
            "slim_texture": f"{NS}:textures/entity/shadow/{k}.png",
            "can_attack": True, "can_sit": False, "follow_owner": True,
            "inherit_equipment": False, "inherit_enchantments": False,
            "max_life_ticks": 6000, "summon_id": f"{NS}:legion",
            "powers": [f"{NS}:shadow/body", f"{NS}:shadow/model_{MODEL_OF[c]}"],
            "offset": {"x": (c % 3) - 1, "y": 0, "z": -1.5}, "space": "local",
            # Au moment de l'apparition : acteur = le Revenant, cible = le clone.
            "bientity_action": {"type": "apoli:and", "actions": [
                {"type": "apoli:actor_action", "action": cmd("tag @s add rvn.owner")},
                {"type": "apoli:target_action", "action": cmd(f"function {NS}:legion/bind {{c:{c}}}")},
                {"type": "apoli:actor_action", "action": cmd("tag @s remove rvn.owner")}]}}

spawner = {"type": "apoli:multiple", "hidden": True}
for c in (1, 2, 3):
    spawner[f"c{c}"] = {"type": "apoli:action_over_time", "interval": 3,
                        "condition": score(f"rvn.q{c}", ">=", 1),
                        "entity_action": seq(clone(c), cmd(f"scoreboard players remove @s rvn.q{c} 1"))}
for c in (4, 5, 6, 7):
    spawner[f"l{c}"] = {"type": "apoli:action_over_time", "interval": 3,
                        "condition": score(f"rvn.q{c}", ">=", 1),
                        "entity_action": seq(clone(c), cmd(f"scoreboard players set @s rvn.q{c} 0"))}
power("legion_spawner", spawner)
wfn("legion/bind", """
    # rvn:legion/bind {c} — en tant que le CLONE qui vient d'apparaître.
    # On le marque, on retient son maître et sa classe, et on recopie les nœuds de la Voie des Ombres.
    tag @s add rvn.shadow
    $tag @s add rvn.sc$(c)
    $scoreboard players set @s rvn.ecls $(c)
    scoreboard players operation @s rvn.eown = @p[tag=rvn.owner] rvn.id
    execute if entity @p[tag=rvn.owner,tag=rvn.p_knights] run tag @s add rvn.knight
    execute if entity @p[tag=rvn.owner,tag=rvn.p_dusk] run tag @s add rvn.sunproof
    execute if entity @p[tag=rvn.owner,tag=rvn.p_monarch] run tag @s add rvn.monarch
    execute if entity @p[tag=rvn.owner,tag=rvn.p_guard] run tag @s add rvn.guard
    particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.6 0.3 0.03 20
""")
wfn("legion/dismiss", """
    # rvn:legion/dismiss — renvoie toutes mes ombres dans l'Ossuaire (elles ne sont pas perdues).
    scoreboard players operation #me rvn.tmp = @s rvn.id
    execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.6 0.3 0.03 15
    execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run kill @s
    scoreboard players set @s rvn.q4 0
    scoreboard players set @s rvn.q5 0
    scoreboard players set @s rvn.q6 0
    scoreboard players set @s rvn.q7 0
    scoreboard players set @s rvn.q1 0
    scoreboard players set @s rvn.q2 0
    scoreboard players set @s rvn.q3 0
    title @s actionbar {"translate":"rvn.msg.dismiss","fallback":"Your shadows sink back into the Ossuary.","color":"dark_purple"}
""")
L("rvn.msg.dismiss", "Your shadows sink back into the Ossuary.", "Tes ombres retournent à l'Ossuaire.")
wfn("legion/upkeep", """
    # rvn:legion/upkeep — toutes les 10 s : 1 âme portée par ombre active. Sans âmes, la Légion se défait.
    scoreboard players operation #me rvn.tmp = @s rvn.id
    scoreboard players set #n rvn.tmp 0
    execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run scoreboard players add #n rvn.tmp 1
    execute if score #n rvn.tmp matches 0 run return 0
    execute if score @s rvn.souls < #n rvn.tmp run return run function rvn:legion/dismiss
    scoreboard players operation @s rvn.souls -= #n rvn.tmp
""")
wfn("legion/sunburn", """
    # rvn:legion/sunburn — en tant qu'une ombre sous le soleil : elle se dissipe (et revient à l'Ossuaire).
    particle minecraft:large_smoke ~ ~1 ~ 0.3 0.6 0.3 0.02 15
    playsound minecraft:block.fire.extinguish neutral @a ~ ~ ~ 0.6 0.8
    kill @s
""")
oss = [f'    tellraw @s ["  ",{{"translate":"rvn.shadow.{CLASSES[c][0]}","fallback":"{CLASSES[c][1]}","color":"gray"}},{{"text":" × ","color":"dark_gray"}},{{"score":{{"name":"@s","objective":"rvn.o{c}"}},"color":"white"}}]' for c in (1, 2, 3)]
oss += [f'    execute if entity @s[tag=rvn.l{c}] run tellraw @s ["  ",{{"text":"★ ","color":"gold"}},{{"translate":"rvn.shadow.{CLASSES[c][0]}","fallback":"{CLASSES[c][1]}","color":"gold"}}]' for c in (4, 5, 6, 7)]
wfn("legion/ossuary", "\n".join([
    "    # rvn:legion/ossuary — affiche le contenu de l'Ossuaire.",
    "    function rvn:legion/count",
    '    tellraw @s ["\\n",{"translate":"rvn.menu.oss_title","fallback":"OSSUARY · %s / %s · active at once: %s","color":"dark_purple","bold":true,"with":[{"score":{"name":"#oss","objective":"rvn.tmp"}},{"score":{"name":"#cap","objective":"rvn.tmp"}},{"score":{"name":"#act","objective":"rvn.tmp"}}]}]',
] + oss))
L("rvn.menu.oss_title", "OSSUARY · %s / %s · active at once: %s", "OSSUAIRE · %s / %s · actives en même temps : %s")

# Les modèles 3D des ombres (géométrie Bedrock, dessinée par rvn_minionart.py) : un pouvoir par modèle,
# donné au clone au moment où il apparaît. Deux couches : l'armure, puis ce qui brille (yeux, runes, fils).
for m in ("soldier", "tracker", "colossus", "legend"):
    power(f"shadow/model_{m}", {"type": "apoli:multiple", "hidden": True,
        "armor": {"type": "apoli:custom_model_render", "mode": "geometry", "model_location": f"{NS}:shadow_{m}",
                  "texture_location": f"{NS}:textures/entity/shadow/geo/{m}.png", "render_type": "cutout_no_cull",
                  "bind_body_parts": True, "visible_while_invisible": False},
        "glow": {"type": "apoli:custom_model_render", "mode": "geometry", "model_location": f"{NS}:shadow_{m}",
                 "texture_location": f"{NS}:textures/entity/shadow/geo/{m}_glow.png", "render_type": "emissive",
                 "bind_body_parts": True, "visible_while_invisible": False}})

# Le corps des ombres : un pouvoir donné aux CLONES (champ "powers" de summon_clone).
power("shadow/body", {
    "type": "apoli:multiple", "hidden": True,
    "tint": {"type": "apoli:model_color", "red": 0.55, "green": 0.5, "blue": 0.8, "alpha": 0.85},
    "mist": {"type": "apoli:particle", "particle": {"type": "minecraft:sculk_soul"}, "frequency": 10,
             "count": 1, "spread": {"x": 0.3, "y": 0.6, "z": 0.3}, "offset_y": 0.6},
    "knight": {"type": "apoli:conditioned_attribute", "tick_rate": 20,
               "condition": {"type": "apoli:has_command_tag", "command_tag": "rvn.knight"},
               "modifiers": [{"attribute": "minecraft:generic.max_health", "operation": "addition", "value": 10.0},
                             {"attribute": "minecraft:generic.attack_damage", "operation": "addition", "value": 1.0}]},
    "tracker": {"type": "apoli:conditioned_attribute", "tick_rate": 20,
                "condition": {"type": "apoli:has_command_tag", "command_tag": "rvn.sc2"},
                "modifiers": [{"attribute": "minecraft:generic.movement_speed", "operation": "multiply_base", "value": 0.3}]},
    "colossus": {"type": "apoli:conditioned_attribute", "tick_rate": 20,
                 "condition": {"type": "apoli:has_command_tag", "command_tag": "rvn.sc3"},
                 "modifiers": [{"attribute": "minecraft:generic.max_health", "operation": "addition", "value": 20.0},
                               {"attribute": "minecraft:generic.scale", "operation": "multiply_base", "value": 0.25},
                               {"attribute": "minecraft:generic.knockback_resistance", "operation": "addition", "value": 0.6}]},
    "legend": {"type": "apoli:conditioned_attribute", "tick_rate": 20,
               "condition": {"type": "apoli:command", "command": "execute if entity @s[scores={rvn.ecls=4..}]",
                             "comparison": ">=", "compare_to": 1},
               "modifiers": [{"attribute": "minecraft:generic.max_health", "operation": "addition", "value": 40.0},
                             {"attribute": "minecraft:generic.attack_damage", "operation": "addition", "value": 3.0},
                             {"attribute": "minecraft:generic.scale", "operation": "multiply_base", "value": 0.15}]},
    "monarch": {"type": "apoli:action_over_time", "interval": 40,
                "condition": {"type": "apoli:has_command_tag", "command_tag": "rvn.monarch"},
                "entity_action": {"type": "apoli:heal", "amount": 1.0}},
})

# --- Points de Voie ----------------------------------------------------------------------
power("skill_points", {
    "type": "apoli:action_over_time", "hidden": True, "interval": 5,
    "condition": score("rvn.sppend", ">=", 1),
    "entity_action": seq(
        {"type": "apoli:add_skill_points", "skill_tree": f"{NS}:revenant", "points": 1},
        cmd("scoreboard players remove @s rvn.sppend 1"),
        cmd('title @s actionbar {"translate":"rvn.msg.point","fallback":"+1 Path point · press K","color":"gold"}')),
})
L("rvn.msg.point", "+1 Path point · press K", "+1 point de Voie · touche K")

# --- L'arbre des Serments ------------------------------------------------------------------
# Une seule arbre, quatre colonnes. La première rangée = les quatre SERMENTS (exclusifs entre eux) :
# en prendre un ferme les trois autres. Tout le reste d'une colonne dépend de son serment.
# Coût d'un serment : 4 points = exactement les points des paliers d'Emprise 1 et 2.
# C'est ce qui place « le Seuil » au palier 2 sans aucune autre règle.
wjson(f"data/{NS}/skill_trees/revenant.json", {
    "name": T("rvn.tree.name", "THE FIVE OATHS", "LES CINQ SERMENTS"),
    "description": T("rvn.tree.desc",
        "START: the five oaths, top row (rank I, 4 points = Dominion 1 + 2). Then go down your branch. END: the keystone at the bottom (rank IV). Points: 2 per Dominion tier, 1 per legendary shadow. Renounce at your Altar.",
        "DÉBUT : les cinq serments, en haut (rang I, 4 points = Emprise 1 + 2). Puis on descend sa branche. FIN : la clé de voûte, en bas (rang IV). Points : 2 par palier d'Emprise, 1 par ombre légendaire. On renie à l'Autel."),
    "icon": {"texture": "minecraft:textures/item/iron_chestplate.png", "width": 16, "height": 16},
    "frame": "challenge",
    "background": f"{NS}:textures/gui/advancements/ash.png",
    "auto_grant": False, "refundable": True,
    "condition": {"type": "origins:origin", "layer": "origins:origin", "origin": f"{NS}:revenant"},
})
OATHS = ["oath_iron", "oath_shadow", "oath_veil", "oath_vigil", "oath_shroud"]
NODES = [
    # id, parent, icône, x, y, coût, cadre, tags posés, pouvoirs donnés, EN nom/desc, FR nom/desc
    # ---------------------------------------------------------------- Serment du Fer
    ("oath_iron", "revenant", "iron", 1, 0, 4, "goal", ["c_iron", "oathed"], ["shell", "shell_fill"],
     "OATH OF IRON · The Tyrant", "You become the fortress. Signature: Shell of Sighs (secondary). Only one shadow may walk with you.",
     "SERMENT DU FER · Le Tyran", "Tu deviens la forteresse. Signature : Carapace de soupirs (active 2). Une seule ombre peut marcher avec toi."),
    ("grasp", "oath_iron", "iron", 0, 1, 1, "task", [], ["grasp"],
     "Grasp of the Dead", "Ternary power (no echo nearby): a claw pulls every target 8 blocks ahead towards you.",
     "Étreinte des morts", "Active 3 (sans écho proche) : une griffe attire vers toi chaque cible à 8 blocs."),
    ("tempered", "oath_iron", "iron", 2, 1, 1, "task", [], ["path/tempered"],
     "Tempered Iron", "In Fortress (4 pieces): +1 armor toughness and +20 % knockback resistance more.",
     "Fer trempé", "En Forteresse (4 pièces) : +1 robustesse et +20 % de résistance au recul en plus."),
    ("judgment", "grasp", "iron", 0, 2, 2, "goal", [], ["judgment"],
     "Ashen Judgment", "Sneak + primary: drag a target into your realm for a 10 s duel.",
     "Jugement des Cendres", "Accroupi + active 1 : emporte une cible dans ton royaume pour un duel de 10 s."),
    ("forge", "tempered", "iron", 2, 2, 1, "goal", ["p_forge"], [],
     "Forge of the Vessel", "At the Altar: infuse each worn armor piece (+1 armor, +0.5 toughness), 30 souls each.",
     "Forge de l'enveloppe", "À l'Autel : imprègne chaque pièce portée (+1 armure, +0,5 robustesse), 30 âmes chacune."),
    ("k_iron", "judgment", "key", 1, 3, 3, "challenge", ["p_indes"], [],
     "KEYSTONE · Indestructible", "The Shell fills twice as fast and holds twice as much.",
     "CLÉ · Indestructible", "La Carapace se remplit deux fois plus vite et contient deux fois plus."),
    # ---------------------------------------------------------------- Serment des Ombres
    ("oath_shadow", "revenant", "shadow", 4, 0, 4, "goal", ["c_shadow", "oathed", "p_knights"], ["oath/rally"],
     "OATH OF SHADOWS · The Necromancer", "Your Legion is your strength. Signature: Rally (secondary). Shadows rise as knights, +1 shadow at once.",
     "SERMENT DES OMBRES · Le Nécromant", "Ta Légion est ta force. Signature : Ralliement (active 2). Tes ombres se lèvent en chevaliers, +1 ombre en même temps."),
    ("legion", "oath_shadow", "shadow", 3, 1, 1, "task", ["p_legion"], [],
     "Wider Legion", "+1 shadow active at once.",
     "Légion élargie", "+1 ombre active en même temps."),
    ("call", "oath_shadow", "shadow", 5, 1, 1, "task", ["p_call"], [],
     "Call of the Grave", "+15 % chance to raise a shadow.",
     "Appel de la tombe", "+15 % de chance de lever une ombre."),
    ("dusk", "legion", "shadow", 3, 2, 2, "goal", ["p_dusk"], [],
     "Dusk Shadows", "Your shadows endure daylight.",
     "Ombres du crépuscule", "Tes ombres supportent le plein jour."),
    ("ossuary", "call", "shadow", 5, 2, 1, "goal", ["p_ossuary"], [],
     "Deep Ossuary", "+4 places in the Ossuary.",
     "Ossuaire profond", "+4 places dans l'Ossuaire."),
    ("k_shadow", "dusk", "key", 4, 3, 3, "challenge", ["p_monarch"], [],
     "KEYSTONE · King of Graves", "+1 shadow active at once, and your shadows slowly mend.",
     "CLÉ · Roi des tombes", "+1 ombre active en même temps, et tes ombres se régénèrent lentement."),
    # ---------------------------------------------------------------- Serment du Voile
    ("oath_veil", "revenant", "realm", 7, 0, 4, "goal", ["c_veil", "oathed", "p_veil"], ["oath/step"],
     "OATH OF THE VEIL · The Ferryman", "The veil is your road. Signature: Veil Step (secondary). Crossing the veil costs no souls.",
     "SERMENT DU VOILE · Le Passeur", "Le voile est ta route. Signature : Pas du voile (active 2). Passer le voile ne coûte plus d'âmes."),
    ("throne", "oath_veil", "realm", 6, 1, 1, "task", ["p_throne"], [],
     "The Throne", "Unlocks the Throne at the Altar: sneak on it 3 s to recover all your health.",
     "Le Trône", "Débloque le Trône à l'Autel : accroupi dessus 3 s, tu récupères toute ta vie."),
    ("night", "oath_veil", "realm", 8, 1, 1, "task", ["p_night"], [],
     "Night Harvest", "At night, every kill gives +1 soul.",
     "Moisson nocturne", "La nuit, chaque mise à mort donne +1 âme."),
    ("deep", "throne", "realm", 6, 2, 2, "goal", ["p_deep"], [],
     "Deep Anchor", "As a Shade, your Anchor only fades under the sun.",
     "Ancrage profond", "En Ombre, ton Ancrage ne baisse plus qu'au soleil."),
    ("mist", "night", "realm", 8, 2, 1, "goal", ["p_mist"], [],
     "Mistwalker", "Veil Step reaches 14 blocks and costs no soul.",
     "Marche-brume", "Le Pas du voile porte à 14 blocs et ne coûte plus d'âme."),
    ("k_realm", "deep", "key", 7, 3, 3, "challenge", ["p_tithe"], [],
     "KEYSTONE · Sovereign", "Every soul you bank at the Altar counts for 1.25.",
     "CLÉ · Souverain", "Chaque âme déposée à l'Autel compte pour 1,25."),
    # ---------------------------------------------------------------- Serment de la Veille
    ("oath_vigil", "revenant", "soul", 10, 0, 4, "goal", ["c_vigil", "oathed"], ["oath/bulwark"],
     "OATH OF THE VIGIL · The Keeper", "You guard the living. Signature: Soul Bulwark (secondary), a shield for every ally around you.",
     "SERMENT DE LA VEILLE · Le Gardien", "Tu veilles sur les vivants. Signature : Rempart d'âmes (active 2), un bouclier pour chaque allié autour de toi."),
    ("pact", "oath_vigil", "soul", 9, 1, 1, "task", ["p_pact"], [],
     "Pact of the Living", "When an ally within 16 blocks kills a creature, you gain its soul too. Fight together, grow together.",
     "Pacte des vivants", "Quand un allié à 16 blocs tue une créature, tu reçois aussi son âme. Combattre ensemble, grandir ensemble."),
    ("reprieve", "oath_vigil", "soul", 11, 1, 1, "task", ["p_reprieve"], [],
     "Reprieve", "When an ally within 12 blocks falls under 3 hearts, you spend 5 souls to keep them standing.",
     "Sursis", "Quand un allié à 12 blocs tombe sous 3 cœurs, tu dépenses 5 âmes pour le garder debout."),
    ("lantern", "pact", "soul", 9, 2, 2, "goal", ["p_lantern"], [],
     "Soul Lantern", "Hostile creatures within 16 blocks of you glow for everyone.",
     "Lanterne des âmes", "Les créatures hostiles à 16 blocs de toi brillent pour tout le monde."),
    ("guard", "reprieve", "soul", 11, 2, 1, "goal", ["p_guard"], [],
     "Warding Shadows", "Your shadows grant Resistance to every player standing near them.",
     "Ombres gardiennes", "Tes ombres donnent Résistance à chaque joueur qui se tient près d'elles."),
    ("k_vigil", "lantern", "key", 10, 3, 3, "challenge", ["p_beacon"], [],
     "KEYSTONE · Beacon", "Every 10 s, allies within 8 blocks slowly regenerate.",
     "CLÉ · Phare", "Toutes les 10 s, les alliés à 8 blocs se régénèrent doucement."),
    # ---------------------------------------------------------------- Serment du Linceul (assassin, rvn_shroud.py)
    ("oath_shroud", "revenant", "shadow", 13, 0, 4, "goal", ["c_shroud", "oathed"], ["oath/meld", "shroud/strike"],
     "OATH OF THE SHROUD · The Wraith", "You strike from the dark. Signature: Shadowmeld (secondary): vanish for 6 s, and your first blow from the shadows deals +6 damage.",
     "SERMENT DU LINCEUL · Le Spectre", "Tu frappes depuis le noir. Signature : Fondu dans l'ombre (active 2) : tu disparais 6 s, et ton premier coup sorti de l'ombre fait +6 dégâts."),
    ("unseen", "oath_shroud", "shadow", 12, 1, 1, "task", [], ["shroud/unseen"],
     "Unseen Edge", "While sneaking or invisible, your blows deal +30 % damage.",
     "Lame invisible", "Accroupi ou invisible, tes coups font +30 % de dégâts."),
    ("mark", "oath_shroud", "shadow", 14, 1, 1, "task", [], ["shroud/mark"],
     "Death Mark", "Your blows mark the target: it glows for 8 s, for you and your allies, and takes +20 % damage from you.",
     "Marque funèbre", "Tes coups marquent la cible : elle brille 8 s, pour toi et tes alliés, et subit +20 % de tes dégâts."),
    ("phantom", "unseen", "shadow", 12, 2, 2, "goal", ["p_phantom"], [],
     "Phantom Step", "During Shadowmeld: Speed II, and falls no longer hurt you.",
     "Pas fantôme", "Pendant le Fondu : Vitesse II, et les chutes ne te blessent plus."),
    ("sever", "mark", "shadow", 14, 2, 1, "goal", [], ["shroud/sever"],
     "Severance", "Your blows deal +5 damage to a target under 30 % health.",
     "Sentence", "Tes coups font +5 dégâts à une cible sous 30 % de sa vie."),
    ("k_shroud", "phantom", "key", 13, 3, 3, "challenge", ["p_wraith"], [],
     "KEYSTONE · The Unseen", "Shadowmeld lasts 10 s. Each kill while hidden extends it by 3 s and mends 2 hearts.",
     "CLÉ · L'Invisible", "Le Fondu dure 10 s. Chaque mise à mort pendant le Fondu le prolonge de 3 s et rend 2 cœurs."),
]
# Icônes : des textures du jeu (propres, lisibles, reconnues d'un coup d'œil).
ICONS = {
    "oath_iron": "item/netherite_chestplate", "grasp": "item/chain", "tempered": "item/iron_ingot",
    "judgment": "item/netherite_sword", "forge": "item/netherite_upgrade_smithing_template", "k_iron": "item/netherite_ingot",
    "oath_shadow": "item/echo_shard", "legion": "item/bone", "call": "item/goat_horn",
    "dusk": "item/phantom_membrane", "ossuary": "item/bundle", "k_shadow": "item/nether_star",
    "oath_veil": "item/ender_eye", "throne": "block/respawn_anchor_top_off", "night": "item/clock_32",
    "deep": "block/lodestone_top", "mist": "item/ender_pearl", "k_realm": "item/heart_of_the_sea",
    "oath_vigil": "item/totem_of_undying", "pact": "item/lead", "reprieve": "item/golden_apple",
    "lantern": "item/soul_lantern", "guard": "item/turtle_helmet", "k_vigil": "block/beacon",
    "oath_shroud": "item/ink_sac", "unseen": "item/spyglass", "mark": "block/target_top",
    "phantom": "item/feather", "sever": "item/iron_sword", "k_shroud": "block/wither_rose",
}
RANK = ["I", "II", "III", "IV"]
for (nid, parent, icon, x, y, cost, frame, tags, pw, en_n, en_d, fr_n, fr_d) in NODES:
    # Rang dans le nom (I = serment, en haut ; IV = clé de voûte, la fin de la branche).
    en_n, fr_n = f"{RANK[y]} · {en_n}", f"{RANK[y]} · {fr_n}"
    if y == 0:
        en_d += " Start of a branch: closes the other oaths."
        fr_d += " Début d'une branche : ferme les autres serments."
    if y == 3:
        en_d += " End of the branch."
        fr_d += " Fin de la branche."
    powers = [f"{NS}:{p}" for p in pw]
    if tags:
        # Pouvoir « drapeau » : il pose des tags tant que le nœud est acquis (les fonctions lisent les tags).
        def tagcmd(op):
            return seq(*[cmd(f"tag @s {op} rvn.{t}") for t in tags])
        power(f"path/{nid}", {"type": "apoli:action_on_callback", "hidden": True,
                              "entity_action_added": tagcmd("add"),
                              "entity_action_gained": tagcmd("add"),
                              "entity_action_lost": tagcmd("remove"),
                              "entity_action_removed": tagcmd("remove")})
        powers.append(f"{NS}:path/{nid}")
    node = {"parent": f"{NS}:{parent}",
            "name": T(f"rvn.node.{nid}.n", en_n, fr_n),
            "description": T(f"rvn.node.{nid}.d", en_d, fr_d),
            "icon": {"texture": f"minecraft:textures/{ICONS[nid]}.png", "width": 16, "height": 16},
            "frame": frame, "cost": {"points": cost}, "placement": [x, y], "powers": powers}
    if nid in OATHS:
        # Les quatre serments s'excluent : c'est le « choix de classe ».
        node["excludes"] = [f"{NS}:{k}" for k in OATHS if k != nid]
    wjson(f"data/{NS}/skill_trees/{nid}.json", node)

power("path/tempered", {"type": "apoli:conditioned_attribute", "hidden": True, "tick_rate": 10,
                        "condition": score("rvn.vessel", "==", 4),
                        "modifiers": [{"attribute": "minecraft:generic.armor_toughness", "operation": "addition", "value": 1.0},
                                      {"attribute": "minecraft:generic.knockback_resistance", "operation": "addition", "value": 0.2}]})

# Clé « Souverain » : le dépôt compte pour 1,25 (on ajoute un quart avant de transférer).
wfn("altar/deposit", """
    # rvn:altar/deposit — les âmes portées passent dans la réserve sûre (rvn.bank).
    # Clé « Souverain » (tag rvn.p_tithe) : +25 % au dépôt.
    scoreboard players operation #q rvn.tmp = @s rvn.souls
    scoreboard players set #4 rvn.tmp 4
    scoreboard players operation #q rvn.tmp /= #4 rvn.tmp
    execute if entity @s[tag=rvn.p_tithe] run scoreboard players operation @s rvn.souls += #q rvn.tmp
    scoreboard players operation @s rvn.bank += @s rvn.souls
    scoreboard players set @s rvn.souls 0
    playsound minecraft:particle.soul_escape player @s ~ ~ ~ 1 0.6
    particle minecraft:sculk_soul ~ ~1 ~ 0.5 0.5 0.5 0.05 30
    function rvn:altar/menu
""")
