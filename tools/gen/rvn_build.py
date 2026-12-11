"""Revenant — générateur du datapack et du resource pack.

Pourquoi un générateur ?
  Une origin, c'est des dizaines de fichiers JSON qui se répètent (noms traduits, conditions
  de score, badges...). Les écrire en Python évite les fautes de frappe et garde les deux
  langues (en_us / fr_fr) synchronisées. Les fichiers produits restent lisibles à la main :
  c'est eux qu'il faut étudier (voir docs/GUIDE_LECTURE.md).

Usage : python rvn_build.py <dossier datapack> <dossier resource pack>
"""
import json, os, sys, shutil, re
from rvn_lore import ORIGIN_DESC, LORE, SPRITE, SPRITE_FALLBACK, EXTRA, BONE

DP, RP = sys.argv[1], sys.argv[2]
NS = "rvn"
LANG = {"en_us": {}, "fr_fr": {}}

# --------------------------------------------------------------------------- helpers

def recolor(s, is_badge):
    """Pas de gris sur l'écran d'origine. Les anciens textes suivaient la convention
    « §fÉtiquette §8→ §7valeur » : on la traduit vers la palette de l'origine
    (étiquettes cyan clair, flèches cyan sombre, valeurs blanches)."""
    if is_badge:
        s = s.replace("\n§f", "\n§b")
    return s.replace("§7", "§f").replace("§8", "§3")


def T(key, en, fr):
    """Texte traduit : enregistre la clé dans les deux fichiers de langue et renvoie le
    composant JSON {translate, fallback}. Le fallback (anglais) s'affiche si le resource
    pack n'est pas chargé."""
    if re.match(r"rvn\.(power|badge|node|tree|oath)\.", key):
        b = key.startswith("rvn.badge.")
        en, fr = recolor(en, b), recolor(fr, b)
    LANG["en_us"][key] = en
    LANG["fr_fr"][key] = fr
    return {"translate": key, "fallback": en}


def L(key, en, fr):
    """Ajoute seulement une entrée de langue (texte utilisé par une fonction)."""
    LANG["en_us"][key] = en
    LANG["fr_fr"][key] = fr


def wjson(rel, obj, root=None):
    p = os.path.join(root or DP, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


def wfn(name, text):
    """Écrit data/rvn/function/<name>.mcfunction. Le texte commence par un en-tête
    pédagogique (# ...)."""
    p = os.path.join(DP, "data", NS, "function", name + ".mcfunction")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    lines = [l[4:] if l.startswith("    ") else l for l in text.strip("\n").split("\n")]
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")


def power(name, obj):
    # Description poétique (rvn_lore.LORE) à la place de l'ancienne description technique,
    # et badges complémentaires (rvn_lore.EXTRA) pour que rien de technique ne se perde.
    if name in LORE and "description" in obj:
        k = obj["description"]["translate"]
        obj["description"] = dict(T(k, *LORE[name]), color=BONE)
    if name in EXTRA:
        obj.setdefault("badges", [])
        for (bk, spr, en, fr) in EXTRA[name]:
            obj["badges"].append(badge(f"rvn.badge.{bk}", en, fr, spr))
    # HUD maison (rvn_hud.py) : on coupe toutes les barres Apoli par défaut...
    def no_bars(o):
        if isinstance(o, dict):
            if "hud_render" in o:
                o["hud_render"] = {"should_render": False}
            for v in o.values():
                no_bars(v)
    no_bars(obj)
    # ... et chaque pouvoir actif note sa recharge pour la case de sa touche.
    if obj.get("type") == "apoli:active_self" and obj.get("cooldown", 0) > 20:
        k = obj["key"]["key"]
        slot = 1 if "primary" in k else 4 if "ternary" in k else (3 if name == "crossing" else 2)
        obj["entity_action"] = seq(cmd(f"function {NS}:hud/cd {{s:{slot},t:{obj['cooldown']}}}"), obj["entity_action"])
    wjson(f"data/{NS}/powers/{name}.json", obj)


# Conditions courantes ------------------------------------------------------

def score(obj, cmp, val):
    return {"type": "apoli:scoreboard", "objective": obj, "comparison": cmp, "compare_to": val}


def AND(*c):
    return {"type": "apoli:and", "conditions": list(c)}


def NOT_SNEAK():
    return {"type": "apoli:sneaking", "inverted": True}


def SNEAK():
    return {"type": "apoli:sneaking"}


def cmd(c):
    return {"type": "apoli:execute_command", "command": c}


def seq(*a):
    return {"type": "apoli:and", "actions": list(a)}


def sound(s, vol=1.0, pitch=1.0):
    return {"type": "apoli:play_sound", "sound": s, "volume": vol, "pitch": pitch}


def badge(key, en, fr, sprite="info"):
    """Badge = icône + infobulle. Icônes maison (rvn_gui.py), dans la DA de l'origine ;
    "fallback" = icône d'Origins si le resource pack manque."""
    short = key.split(".")[-1]
    spr = SPRITE.get(short) or SPRITE_FALLBACK.get(sprite, sprite)
    return {"type": "origins:tooltip",
            "sprite": f"{NS}:textures/gui/badge/{spr}.png",
            "fallback": "origins:textures/gui/badge/isaacfanta/info.png",
            "text": T(key, en, fr)}


def key(k):
    return {"key": f"key.origins.{k}_active", "continuous": False}


def ECHO_NEAR(inverted=False):
    """Un écho (ombre de victime) flotte à 6 blocs ou moins."""
    return {"type": "apoli:command", "command": "execute if entity @e[type=minecraft:marker,tag=rvn.echo,distance=..6]",
            "comparison": ">=", "compare_to": 1, "inverted": inverted}


IN_REACH = {"type": "apoli:dimension", "dimension": f"{NS}:ashen_reach"}

# ===========================================================================
# 1. pack.mcmeta, couche d'origine, origine
# ===========================================================================

wjson("pack.mcmeta", {"pack": {"pack_format": 48, "description": T(
    "rvn.pack.data", "§8§lREVENANT §7» §fThe Ironbound\n§7Origin · souls & iron",
    "§8§lREVENANT §7» §fL'Enchâssé\n§7Origin · âmes & fer")}})

# Ajoute notre origine à la couche standard d'Origins sans remplacer les autres.
wjson("data/origins/origin_layers/origin.json", {"replace": False, "origins": [f"{NS}:revenant"]})

POWERS = [
    "core", "vessel", "anchor", "souls", "undying", "iron_sinks", "dark_tide",
    "smash", "usurp", "arise", "legion", "legion_spawner", "crossing",
    "altar", "reach", "skill_points", "oaths", "oath_queue", "hud", "spirit", "sight",
]
# Ces pouvoirs ne sont PAS dans l'origine : ce sont les nœuds de l'arbre des Voies qui les donnent
# (skill_trees/*.json). C'est ce qui rend la progression non linéaire.
TREE_POWERS = ["shell", "shell_fill", "grasp", "judgment"]

def origin_desc():
    """La description : une bannière dessinée (police rvn:slice, 3 tranches de 12 px),
    puis des paragraphes de lore, chacun avec sa couleur. Aucun chiffre ici : les règles
    sont dans les badges des pouvoirs."""
    parts = [{"translate": "rvn.origin.banner", "fallback": "\ue500\n\ue501\n\ue502\n",
              "font": f"{NS}:slice", "color": "white"}]
    L("rvn.origin.banner", "\ue500\n\ue501\n\ue502\n", "\ue500\n\ue501\n\ue502\n")
    for i, e in enumerate(ORIGIN_DESC):
        nxt = ORIGIN_DESC[i + 1][0] if i + 1 < len(ORIGIN_DESC) else None
        if e[0] == "§div":
            parts.append({"text": "\n", "font": f"{NS}:slice", "color": "white"})
            continue
        k, col, it, en, fr = e
        L(f"rvn.origin.{k}", en, fr)
        parts.append({"translate": f"rvn.origin.{k}", "fallback": en, "color": col, "italic": it})
        if nxt:
            # Une ligne vide entre deux paragraphes ; un simple retour avant un séparateur.
            parts.append({"text": "\n" if nxt == "§div" else "\n\n"})
    return {"text": "", "extra": parts}


wjson(f"data/{NS}/origins/revenant.json", {
    "name": dict(T("rvn.origin.name", "Revenant", "Revenant"), color="#C8FFF8"),
    "description": origin_desc(),
    "icon": {"id": "minecraft:iron_chestplate"},
    "order": 200,
    "impact": 3,
    # L'UNIQUE : un seul joueur peut être Revenant dans ce monde (champ natif d'Origins 1.55).
    "max_players": 1,
    "powers": [f"{NS}:{p}" for p in POWERS],
    # Le skin de l'écran (images dessinées par tools/gen/rvn_gui.py).
    "custom_gui": {"background": f"{NS}:textures/gui/origin",
                   "impact_name": T("rvn.gui.impact", "Dominion", "Emprise")},
})

# ===========================================================================
# 2. Tags, type de dégâts, dimension
# ===========================================================================

METALS = ["chainmail", "iron", "golden", "diamond", "netherite"]
wjson(f"data/{NS}/tags/item/vessel.json", {"values": [
    f"minecraft:{m}_{p}" for m in METALS for p in ("helmet", "chestplate", "leggings", "boots")]})

wjson(f"data/{NS}/tags/entity_type/greater_souls.json", {"values": [
    "minecraft:ender_dragon", "minecraft:wither", "minecraft:warden", "minecraft:elder_guardian"]})
wjson(f"data/{NS}/tags/entity_type/unjudgeable.json", {"values": [f"#{NS}:greater_souls"]})
wjson(f"data/{NS}/tags/entity_type/hostile.json", {"values": [f"minecraft:{e}" for e in (
    "zombie", "husk", "drowned", "zombie_villager", "skeleton", "stray", "bogged", "wither_skeleton",
    "creeper", "spider", "cave_spider", "enderman", "endermite", "silverfish", "witch", "slime",
    "magma_cube", "blaze", "ghast", "phantom", "pillager", "vindicator", "evoker", "illusioner",
    "ravager", "vex", "piglin_brute", "hoglin", "zoglin", "guardian", "elder_guardian", "shulker",
    "breeze", "warden", "wither", "ender_dragon")]})

# Type de dégâts « âme » : permet un message de mort propre et d'être reconnu par d'autres packs.
wjson(f"data/{NS}/damage_type/soul.json", {"message_id": "rvn.soul", "exhaustion": 0.0, "scaling": "never"})
L("death.attack.rvn.soul", "%1$s was reaped by a soul", "%1$s a été moissonné par une âme")
L("death.attack.rvn.soul.player", "%1$s was reaped by %2$s", "%1$s a été moissonné par %2$s")

# --- Les Confins Cendrés : type de dimension + biome + dimension ------------
wjson(f"data/{NS}/dimension_type/ashen.json", {
    "ultrawarm": False, "natural": False, "piglin_safe": False, "has_raids": False,
    "bed_works": True, "respawn_anchor_works": False,
    "has_skylight": False, "has_ceiling": False, "fixed_time": 18000,
    "ambient_light": 0.08, "coordinate_scale": 1.0,
    "min_y": 0, "height": 256, "logical_height": 256,
    "infiniburn": "#minecraft:infiniburn_overworld",
    "effects": "minecraft:the_nether",
    "monster_spawn_light_level": 0, "monster_spawn_block_light_limit": 0})

wjson(f"data/{NS}/worldgen/biome/ashen_reach.json", {
    "has_precipitation": False, "temperature": 0.5, "downfall": 0.0,
    "effects": {
        "fog_color": 0x55565c, "sky_color": 0x3a3a40,
        "water_color": 0x3f4a55, "water_fog_color": 0x22262b,
        "particle": {"options": {"type": "minecraft:white_ash"}, "probability": 0.035},
        "ambient_sound": "minecraft:ambient.soul_sand_valley.loop",
        "mood_sound": {"sound": "minecraft:ambient.soul_sand_valley.mood", "tick_delay": 6000,
                        "block_search_extent": 8, "offset": 2.0},
        "additions_sound": {"sound": "minecraft:ambient.soul_sand_valley.additions", "tick_chance": 0.0111}},
    "spawners": {}, "spawn_costs": {}, "carvers": {}, "features": []})

# Monde plat : bedrock (y0), deepslate (1-28), tuf (29-34). On marche donc à y = 35.
wjson(f"data/{NS}/dimension/ashen_reach.json", {
    "type": f"{NS}:ashen",
    "generator": {"type": "minecraft:flat", "settings": {
        "biome": f"{NS}:ashen_reach", "lakes": False, "features": False,
        "structure_overrides": [],
        "layers": [{"block": "minecraft:bedrock", "height": 1},
                   {"block": "minecraft:deepslate", "height": 28},
                   {"block": "minecraft:tuff", "height": 6}]}}})
L("dimension.rvn.ashen_reach", "Ashen Reach", "Confins Cendrés")

# --- Forge de l'enveloppe : un modificateur d'objet par emplacement ---------
for slot in ("head", "chest", "legs", "feet"):
    wjson(f"data/{NS}/item_modifier/infuse_{slot}.json", [
        {"function": "minecraft:set_attributes", "replace": False, "modifiers": [
            {"id": f"{NS}:infused_armor_{slot}", "attribute": "minecraft:generic.armor",
             "amount": 1.0, "operation": "add_value", "slot": slot},
            {"id": f"{NS}:infused_toughness_{slot}", "attribute": "minecraft:generic.armor_toughness",
             "amount": 0.5, "operation": "add_value", "slot": slot}]},
        {"function": "minecraft:set_custom_data", "tag": "{rvn_infused:1b}"},
        {"function": "minecraft:set_lore", "mode": "append", "lore": [
            T("rvn.item.infused", "Soul-infused", "Imprégné d'âmes") | {"color": "dark_aqua", "italic": False}]}])

# --- Prédicat : accroupi (utilisé par le trône) -------------------------------
wjson(f"data/{NS}/predicate/sneaking.json", {"condition": "minecraft:entity_properties", "entity": "this",
                                            "predicate": {"flags": {"is_sneaking": True}}})

wjson("data/minecraft/tags/function/load.json", {"values": [f"{NS}:load"]})
wjson("data/minecraft/tags/function/tick.json", {"values": [f"{NS}:tick"]})

# ===========================================================================
# 3. Les pouvoirs (powers/)
# ===========================================================================

# --- core : le battement de cœur ------------------------------------------------
power("core", {
    "type": "apoli:multiple",
    "hidden": True,
    # Chaque tick, tant que le joueur a ce pouvoir, on lance la logique du Revenant.
    # C'est la façon la plus simple de faire tourner une fonction « seulement pour les
    # joueurs de cette origine », sans tag à gérer.
    "tick": {"type": "apoli:action_over_time", "interval": 1,
             "entity_action": cmd(f"function {NS}:tick/player")},
    # Le cycle de vie : choisir l'origine, la perdre, réapparaître.
    "life": {"type": "apoli:action_on_callback",
             # L'arbre des Voies : effacé et redonné quand on choisit l'origine, retiré quand on la perd.
             "entity_action_gained": seq(
                 cmd(f"function {NS}:origin/gained"),
                 {"type": "apoli:reset_skills", "tree": f"{NS}:revenant", "refund": False},
                 {"type": "apoli:add_skill_points", "skill_tree": f"{NS}:revenant", "points": -100000},
                 {"type": "apoli:grant_skill_tree", "skill_tree": f"{NS}:revenant"}),
             "entity_action_added": seq(
                 cmd(f"function {NS}:origin/added"),
                 {"type": "apoli:grant_skill_tree", "skill_tree": f"{NS}:revenant"}),
             "entity_action_lost": seq(
                 cmd(f"function {NS}:origin/lost"),
                 {"type": "apoli:reset_skills", "tree": f"{NS}:revenant", "refund": False},
                 {"type": "apoli:revoke_skill_tree", "skill_tree": f"{NS}:revenant"}),
             "entity_action_respawned": cmd(f"function {NS}:origin/respawned")},
    # Apoli sait tester le soleil, pas les fonctions : on traduit la condition en tag.
    "sun": {"type": "apoli:action_over_time", "interval": 1,
            "condition": {"type": "apoli:exposed_to_sun"},
            "entity_action": cmd("tag @s add rvn.sun")},
    "possess_flag": {"type": "apoli:action_over_time", "interval": 1,
                     "condition": {"type": "apoli:possessing"},
                     "entity_action": cmd("tag @s add rvn.possessing")},
    "possess_end": {"type": "apoli:action_over_time", "interval": 1,
                    "condition": AND({"type": "apoli:possessing"}, {"type": "apoli:scoreboard", "objective": "rvn.ust", "comparison": "<=", "compare_to": 0}),
                    "entity_action": {"type": "apoli:end_possession"}},
})

# --- vessel : l'Enveloppe -----------------------------------------------------
def vessel_hp(n):
    return {"type": "apoli:conditioned_attribute", "tick_rate": 10,
            "condition": score("rvn.vessel", ">=", n),
            "modifiers": [
                {"attribute": "minecraft:generic.max_health", "operation": "addition", "value": 2.0},
                {"attribute": "minecraft:generic.knockback_resistance", "operation": "addition", "value": 0.1}]}

SHADE = score("rvn.vessel", "==", 0)
power("vessel", {
    "type": "apoli:multiple",
    "name": T("rvn.power.vessel.name", "§fThe Vessel", "§fL'Enveloppe"),
    "description": T("rvn.power.vessel.desc",
        "§7Your body is your §fmetal armor§7. Each piece (chainmail, iron, gold, diamond, netherite) gives §a+1 heart§7 and §a+10 %§7 knockback resistance. Four pieces make you a §fFortress§7. Without any, you are a §bShade§7: translucent, weak §c(-75 % damage)§7, and fading.",
        "§7Ton corps, c'est ton §farmure en métal§7. Chaque pièce (mailles, fer, or, diamant, netherite) donne §a+1 cœur§7 et §a+10 %§7 de résistance au recul. Quatre pièces font de toi une §fForteresse§7. Sans aucune, tu n'es qu'une §bOmbre§7 : translucide, faible §c(-75 % de dégâts)§7, et tu t'effaces."),
    "badges": [badge("rvn.badge.vessel", "§f§lVESSEL\n§f0 §8→ §bShade §7(-75 % dmg, fading)\n§f1+ §8→ §7Dark Tide\n§f2+ §8→ §7Grave Smash\n§f4 §8→ §7Fortress: +2 toughness, -8 % speed\n§8Leather and turtle shell do not count.",
                     "§f§lENVELOPPE\n§f0 §8→ §bOmbre §7(-75 % dégâts, effacement)\n§f1+ §8→ §7Marée funèbre\n§f2+ §8→ §7Écrasement\n§f4 §8→ §7Forteresse : +2 robustesse, -8 % vitesse\n§8Le cuir et la carapace de tortue ne comptent pas.", "passive")],
    "hp1": vessel_hp(1), "hp2": vessel_hp(2), "hp3": vessel_hp(3), "hp4": vessel_hp(4),
    "fortress": {"type": "apoli:conditioned_attribute", "tick_rate": 10,
                 "condition": score("rvn.vessel", "==", 4),
                 "modifiers": [
                     {"attribute": "minecraft:generic.armor_toughness", "operation": "addition", "value": 2.0},
                     {"attribute": "minecraft:generic.movement_speed", "operation": "multiply_base", "value": -0.08}]},
    # --- L'Ombre (0 pièce) ---
    "shade_body": {"type": "apoli:model_color", "condition": SHADE,
                   "red": 0.62, "green": 0.75, "blue": 0.85, "alpha": 0.35},
    "shade_weak": {"type": "apoli:modify_damage_dealt", "condition": SHADE,
                   "modifier": {"operation": "multiply_total_multiplicative", "amount": -0.75}},
    "shade_fall": {"type": "apoli:invulnerability", "condition": SHADE,
                   "damage_condition": {"type": "apoli:in_tag", "tag": "minecraft:is_fall"}},
    "shade_float": {"type": "apoli:action_over_time", "interval": 10,
                    "condition": AND(SHADE, {"type": "apoli:possessing", "inverted": True}),
                    "entity_action": {"type": "apoli:apply_effect", "effect": {
                        "effect": "minecraft:slow_falling", "duration": 15, "amplifier": 0,
                        "is_ambient": True, "show_particles": False, "show_icon": False}}},
    "shade_mist": {"type": "apoli:particle", "condition": SHADE,
                   "particle": {"type": "minecraft:soul"}, "frequency": 6, "count": 1,
                   "spread": {"x": 0.3, "y": 0.6, "z": 0.3}, "offset_y": 0.8,
                   "visible_while_invisible": True},
})

# --- anchor : l'Ancrage (jauge d'effacement) -----------------------------------
power("anchor", {
    "type": "apoli:resource",
    "name": T("rvn.power.anchor.name", "§bAnchor", "§bAncrage"),
    "description": T("rvn.power.anchor.desc",
        "§7How firmly you hold on to the world of the living. As a §bShade§7 it drops by §c1 %/s§7 (§c3 %/s§7 under the sun). Wear armor or enter your realm to restore it. At §c0 %§7 you are §ctorn away§7 into the Ashen Reach.",
        "§7À quel point tu restes accroché au monde des vivants. En §bOmbre§7 il baisse de §c1 %/s§7 (§c3 %/s§7 au soleil). Porte une armure ou rentre dans ton royaume pour le restaurer. À §c0 %§7 tu es §carraché au monde§7 et jeté dans les Confins Cendrés."),
    "min": 0, "max": 100, "start_value": 100,
    "hud_render": {"should_render": True, "sprite_location": "apoli:textures/gui/resource_bar.png", "icon_index": 7},
    "badges": [badge("rvn.badge.anchor", "§b§lANCHOR\n§fShade §8→ §c-1 %/s§7, §c-3 %/s §7in sunlight\n§fArmor or realm §8→ §a+2 %/s\n§fPossessing §8→ §7frozen\n§f0 % §8→ §ctorn into the Ashen Reach",
                     "§b§lANCRAGE\n§fOmbre §8→ §c-1 %/s§7, §c-3 %/s §7au soleil\n§fArmure ou royaume §8→ §a+2 %/s\n§fPossession §8→ §7figé\n§f0 % §8→ §carraché vers les Confins", "bar")],
})

# --- souls : la moisson ----------------------------------------------------------
def harvest(cond, n, heal):
    return {"type": "apoli:self_action_on_kill",
            "target_condition": cond,
            "entity_action": seq(
                cmd(f"function {NS}:souls/gain {{n:{n}}}"),
                {"type": "apoli:heal", "amount": heal},
                {"type": "apoli:spawn_particles", "particle": {"type": "minecraft:sculk_soul"},
                 "count": 6 if n < 5 else 20, "speed": 0.03, "force": False,
                 "spread": {"x": 0.4, "y": 0.6, "z": 0.4}, "offset_y": 1.0},
                sound("minecraft:particle.soul_escape", 1.0, 0.8))}

def is_type(sel):
    return {"type": "apoli:command", "command": f"execute if entity @s[{sel}]", "comparison": ">=", "compare_to": 1}

power("souls", {
    "type": "apoli:multiple",
    "name": T("rvn.power.souls.name", "§3Soul Harvest", "§3Moisson d'âmes"),
    "description": T("rvn.power.souls.desc",
        "§7Every kill tears out a soul: §a+1 soul and +½ heart§7 (player §a+5§7, boss §a+25§7). You can only §fcarry§7 so many: when you die you §close half§7 of them. Bank them at your §fAltar§7 to keep them safe and spend them.",
        "§7Chaque mise à mort arrache une âme : §a+1 âme et +½ cœur§7 (joueur §a+5§7, boss §a+25§7). Tu n'en §fportes§7 qu'un nombre limité : à ta mort tu en §cperds la moitié§7. Dépose-les à ton §fAutel§7 pour les mettre à l'abri et les dépenser."),
    "badges": [badge("rvn.badge.souls", "§3§lSOULS\n§fCreature §8→ §a+1§7, +½ heart\n§fPlayer §8→ §a+5§7, +1 heart\n§fBoss §8→ §a+25§7, +4 hearts\n§fCarry limit §8→ §750 + 50 per Dominion tier\n§fDeath §8→ §chalf the carried souls are lost",
                     "§3§lÂMES\n§fCréature §8→ §a+1§7, +½ cœur\n§fJoueur §8→ §a+5§7, +1 cœur\n§fBoss §8→ §a+25§7, +4 cœurs\n§fLimite portée §8→ §750 + 50 par palier d'Emprise\n§fMort §8→ §cla moitié des âmes portées est perdue", "bar")],
    # La jauge visible : un miroir du score rvn.souls (mis à jour par hud/sync).
    "bar": {"type": "apoli:resource", "min": 0, "max": 300, "start_value": 0,
            "hud_render": {"should_render": True, "sprite_location": "apoli:textures/gui/resource_bar.png", "icon_index": 4}},
    "greater": harvest(is_type(f"type=#{NS}:greater_souls"), 25, 8),
    "player": harvest({"type": "apoli:entity_type", "entity_type": "minecraft:player"}, 5, 2),
    "lesser": harvest(is_type(f"type=!minecraft:player,type=!#{NS}:greater_souls"), 1, 1),
    # L'écho : la victime laisse son ombre 6 s (voir rvn:echo/spawn). Action « bi-entité » :
    # l'acteur (moi) note son id, puis la cible (la victime) fait apparaître l'écho à sa position.
    "echo": {"type": "apoli:action_on_kill",
             "bientity_action": {"type": "apoli:and", "actions": [
                 {"type": "apoli:actor_action", "action": cmd("scoreboard players operation #k rvn.tmp = @s rvn.id")},
                 {"type": "apoli:target_action", "action": cmd(f"function {NS}:echo/spawn")}]}},
    # Victoire pendant un Jugement : la cible portait le tag rvn.judged.
    "verdict": {"type": "apoli:self_action_on_kill",
                "target_condition": {"type": "apoli:has_command_tag", "command_tag": "rvn.judged"},
                "entity_action": cmd(f"function {NS}:judgment/victory")},
})

# --- undying : mort-vivant ------------------------------------------------------
power("undying", {
    "type": "apoli:multiple",
    "name": T("rvn.power.undying.name", "§8Undying Hunger", "§8Faim des morts"),
    "description": T("rvn.power.undying.desc",
        "§7You are dead: you §cnever regenerate§7 on your own and §ccannot eat§7, but you never starve. Only souls, your Shell and your realm mend you.",
        "§7Tu es mort : tu ne §crégénères jamais§7 seul et tu §cne peux pas manger§7, mais tu n'as jamais faim. Seules les âmes, ta Carapace et ton royaume te recousent."),
    "no_regen": {"type": "apoli:disable_regen"},
    "no_food": {"type": "apoli:prevent_item_use", "item_condition": {"type": "apoli:food"}},
    "no_hunger": {"type": "apoli:modify_exhaustion",
                  "modifier": {"operation": "add_multiplied_total", "amount": -1.0}},
})

# --- iron_sinks : le fer coule -------------------------------------------------
power("iron_sinks", {
    "type": "apoli:action_over_time",
    "name": T("rvn.power.iron_sinks.name", "§8Iron Sinks", "§8Le fer coule"),
    "description": T("rvn.power.iron_sinks.desc",
        "§7With §f3 pieces§7 or more, you §csink§7 in water. Take your armor off to swim... and become a Shade.",
        "§7Avec §f3 pièces§7 ou plus, tu §ccoules§7 dans l'eau. Retire ton armure pour nager... et deviens une Ombre."),
    "interval": 1,
    "condition": AND(score("rvn.vessel", ">=", 3), {"type": "apoli:submerged_in", "fluid": "minecraft:water"}),
    "entity_action": {"type": "apoli:add_velocity", "y": -0.035, "space": "world"},
})

# --- dark_tide : Marée funèbre --------------------------------------------------
power("dark_tide", {
    "type": "apoli:multiple",
    "name": T("rvn.power.dark_tide.name", "§7Dark Tide", "§7Marée funèbre"),
    "description": T("rvn.power.dark_tide.desc",
        "§7Each hit gives a §fcharge§7 (3 max, 4 s). At 3 charges, an aura of ashes hurts nearby hostiles (§c1 dmg/s§7, radius 4) and you gain §aSpeed I§7. Needs at least 1 armor piece.",
        "§7Chaque coup donne une §fcharge§7 (3 max, 4 s). À 3 charges, une aura de cendres blesse les hostiles proches (§c1 dégât/s§7, rayon 4) et tu gagnes §aVitesse I§7. Demande au moins 1 pièce d'armure."),
    "badges": [badge("rvn.badge.tide", "§7§lDARK TIDE\n§fHit §8→ §7+1 charge (3 max, 4 s)\n§f3 charges §8→ §7aura 1 dmg/s, radius 4, Speed I\n§fDominion 5 §8→ §7radius 6",
                     "§7§lMARÉE FUNÈBRE\n§fCoup §8→ §7+1 charge (3 max, 4 s)\n§f3 charges §8→ §7aura 1 dégât/s, rayon 4, Vitesse I\n§fEmprise 5 §8→ §7rayon 6", "passive")],
    "hit": {"type": "apoli:self_action_on_hit", "condition": score("rvn.vessel", ">=", 1),
            "entity_action": cmd(f"function {NS}:tide/hit")},
    "bar": {"type": "apoli:resource", "min": 0, "max": 3, "start_value": 0,
            "hud_render": {"should_render": True, "sprite_location": "apoli:textures/gui/resource_bar.png", "icon_index": 2}},
})

# --- smash : Écrasement ----------------------------------------------------------
power("smash", {
    "type": "apoli:active_self",
    "name": T("rvn.power.smash.name", "§fGrave Smash", "§fÉcrasement"),
    "description": T("rvn.power.smash.desc",
        "§7§f[Primary]§7 Slam the ground in a line (5 blocks): §c5 soul damage§7 (+1 per Dominion tier), §c+50 %§7 if only one target is hit. Needs 2 armor pieces. Cooldown 6 s.",
        "§7§f[Active 1]§7 Frappe le sol en ligne (5 blocs) : §c5 dégâts d'âme§7 (+1 par palier d'Emprise), §c+50 %§7 si une seule cible est touchée. Demande 2 pièces d'armure. Recharge 6 s."),
    "badges": [badge("rvn.badge.smash", "§f§lGRAVE SMASH\n§fKey §8→ §7primary active\n§fDamage §8→ §75 + Dominion\n§fSingle target §8→ §7×1.5\n§fCooldown §8→ §76 s",
                     "§f§lÉCRASEMENT\n§fTouche §8→ §7active 1\n§fDégâts §8→ §75 + Emprise\n§fCible seule §8→ §7×1,5\n§fRecharge §8→ §76 s", "active")],
    "key": key("primary"), "cooldown": 120,
    "hud_render": {"should_render": True, "sprite_location": "apoli:textures/gui/resource_bar.png", "icon_index": 1},
    "condition": AND(NOT_SNEAK(), score("rvn.vessel", ">=", 2)),
    "entity_action": seq(
        cmd("tag @s add rvn.caster"),
        # Le rayon : il marque (tag) chaque entité vivante traversée sur 5 blocs.
        {"type": "apoli:raycast", "distance": 5.0, "block": True, "entity": True,
         "shape_type": "collider", "fluid_handling": "none",
         "pierce_entities": True, "radius": 1.0,
         "particle": {"type": "minecraft:sculk_soul"}, "spacing": 0.6,
         "bientity_condition": {"type": "apoli:target_condition", "condition": {"type": "apoli:living"}},
         "bientity_action": {"type": "apoli:target_action", "action": cmd("tag @s add rvn.smash_hit")}},
        # Puis une fonction compte les cibles et applique les dégâts.
        cmd(f"function {NS}:smash/resolve"),
        sound("minecraft:entity.iron_golem.attack", 1.0, 0.6),
        sound("minecraft:block.anvil.land", 0.5, 0.5)),
})

# --- usurp : Usurpation (Ombre seulement) ---------------------------------------
power("usurp", {
    "type": "apoli:active_self",
    "name": T("rvn.power.usurp.name", "§bUsurpation", "§bUsurpation"),
    "description": T("rvn.power.usurp.desc",
        "§7§f[Primary, as a Shade]§7 Slip into the creature you look at and §bpossess§7 it. The stronger it is (max health, armor), the lower your chances and the shorter the hold: up to 30 s for a weak creature, 5 s for a giant. Your Anchor stops fading meanwhile. Bosses resist. Cooldown 60 s. §8(experimental)",
        "§7§f[Active 1, en Ombre]§7 Glisse-toi dans la créature que tu regardes et §bpossède-la§7. Plus elle est forte (PV max, armure), plus tes chances baissent et plus la prise est courte : jusqu'à 30 s pour une créature faible, 5 s pour un géant. Ton Ancrage ne baisse plus pendant ce temps. Les boss résistent. Recharge 60 s. §8(expérimental)"),
    "key": key("primary"), "cooldown": 1200,
    "hud_render": {"should_render": True, "sprite_location": "apoli:textures/gui/resource_bar.png", "icon_index": 6},
    "condition": AND(NOT_SNEAK(), SHADE, {"type": "apoli:possessing", "inverted": True}),
    "entity_action": seq(
        {"type": "apoli:raycast", "distance": 6.0, "block": True, "entity": True,
         "shape_type": "collider", "fluid_handling": "none",
         "particle": {"type": "minecraft:soul"}, "spacing": 0.4,
         "bientity_condition": {"type": "apoli:target_condition", "condition": AND(
             {"type": "apoli:living"},
             is_type(f"type=!minecraft:player,type=!#{NS}:unjudgeable"))},
         "bientity_action": {"type": "apoli:and", "actions": [
             {"type": "apoli:target_action", "action": cmd(f"function {NS}:usurp/roll")},
             {"type": "apoli:if_else",
              "condition": {"type": "apoli:target_condition", "condition": {"type": "apoli:scoreboard", "objective": "rvn.uok", "comparison": ">=", "compare_to": 1}},
              "if_action": {"type": "apoli:and", "actions": [
                  {"type": "apoli:actor_action", "action": cmd(f"function {NS}:usurp/ok")},
                  {"type": "apoli:possess", "duration": 600}]},
              "else_action": {"type": "apoli:actor_action", "action": cmd(f"function {NS}:usurp/fail")}}]}},
        sound("minecraft:particle.soul_escape", 1.0, 0.5)),
})

# --- shell : Carapace de soupirs -------------------------------------------------
power("shell", {
    "type": "apoli:active_self",
    "name": T("rvn.power.shell.name", "§3Shell of Sighs", "§3Carapace de soupirs"),
    "description": T("rvn.power.shell.desc",
        "§7§f[Secondary]§7 Your hits (and a little the hits you take) fill a reserve. Release it as §aabsorption§7 for 4 s; press again within those 4 s to turn what is left into §ahealing§7. Cooldown 12 s. §8(Path of Iron)",
        "§7§f[Active 2]§7 Tes coups (et un peu ceux que tu reçois) remplissent une réserve. Libère-la en §aabsorption§7 pendant 4 s ; rappuie pendant ces 4 s pour changer ce qui reste en §asoin§7. Recharge 12 s. §8(Voie du Fer)"),
    "badges": [badge("rvn.badge.shell", "§3§lSHELL OF SIGHS\n§fYour hit §8→ §7+1.5 reserve\n§fHit taken §8→ §7+0.5 reserve\n§fMax §8→ §78 HP\n§fPress §8→ §7absorption 4 s\n§fPress again §8→ §7heal what is left\n§fCooldown §8→ §712 s",
                     "§3§lCARAPACE DE SOUPIRS\n§fTon coup §8→ §7+1,5 réserve\n§fCoup reçu §8→ §7+0,5 réserve\n§fMax §8→ §78 PV\n§fAppui §8→ §7absorption 4 s\n§fRappui §8→ §7soigne ce qui reste\n§fRecharge §8→ §712 s", "active")],
    "key": {"key": "key.origins.secondary_active", "continuous": False}, "cooldown": 10,
    "hud_render": {"should_render": False},
    "condition": NOT_SNEAK(),
    "entity_action": cmd(f"function {NS}:shell/press"),
})

# --- grasp : Étreinte (100 % Apoli, sans fonction) ------------------------------
power("grasp", {
    "type": "apoli:active_self",
    "name": T("rvn.power.grasp.name", "§5Grasp of the Dead", "§5Étreinte des morts"),
    "description": T("rvn.power.grasp.desc",
        "§7§f[Ternary]§7 A claw of ash reaches 8 blocks ahead: §c4 soul damage§7 and §dpulls§7 every target towards you. Cooldown 10 s. §8(Path of Iron)",
        "§7§f[Active 3]§7 Une griffe de cendres frappe 8 blocs devant toi : §c4 dégâts d'âme§7 et §dattire§7 chaque cible vers toi. Recharge 10 s. §8(Voie du Fer)"),
    "key": key("ternary"), "cooldown": 200,
    "hud_render": {"should_render": True, "sprite_location": "apoli:textures/gui/resource_bar.png", "icon_index": 3},
    # Même touche que « Lever » : l'Étreinte ne part que s'il n'y a AUCUN écho à portée.
    "condition": AND(NOT_SNEAK(), ECHO_NEAR(True)),
    "entity_action": seq(
        {"type": "apoli:raycast", "distance": 8.0, "block": True, "entity": True,
         "shape_type": "collider", "fluid_handling": "none",
         "pierce_entities": True, "radius": 1.5,
         "particle": {"type": "minecraft:soul_fire_flame"}, "spacing": 0.5,
         "bientity_condition": {"type": "apoli:target_condition", "condition": {"type": "apoli:living"}},
         # Une action « bi-entité » agit sur la paire (moi = acteur, eux = cible).
         "bientity_action": {"type": "apoli:and", "actions": [
             {"type": "apoli:damage", "amount": 4.0, "damage_type": f"{NS}:soul"},
             {"type": "apoli:add_velocity", "reference": "position", "z": -1.3, "y": 0.35}]}},
        sound("minecraft:entity.warden.attack_impact", 0.8, 1.4)),
})

# --- judgment : Jugement des Cendres ----------------------------------------------
power("judgment", {
    "type": "apoli:active_self",
    "name": T("rvn.power.judgment.name", "§4Ashen Judgment", "§4Jugement des Cendres"),
    "description": T("rvn.power.judgment.desc",
        "§7§f[Sneak + Primary]§7 Drag the creature you look at into §fyour realm§7 for §f10 s§7: no one can help it. If it dies there: §a+10 souls§7, §aStrength§7 and §aResistance§7 for 90 s. Bosses cannot be judged. Cooldown 150 s. §8(Path of Iron)",
        "§7§f[Accroupi + Active 1]§7 Entraîne la créature que tu regardes dans §fton royaume§7 pendant §f10 s§7 : personne ne peut l'aider. Si elle y meurt : §a+10 âmes§7, §aForce§7 et §aRésistance§7 pendant 90 s. Les boss ne peuvent pas être jugés. Recharge 150 s. §8(Voie du Fer)"),
    "badges": [badge("rvn.badge.judgment", "§4§lASHEN JUDGMENT\n§fKey §8→ §7sneak + primary\n§fRange §8→ §710 blocks\n§fDuel §8→ §710 s in your realm\n§fVictory §8→ §7+10 souls, Strength I + Resistance I 90 s\n§fCooldown §8→ §7150 s",
                     "§4§lJUGEMENT DES CENDRES\n§fTouche §8→ §7accroupi + active 1\n§fPortée §8→ §710 blocs\n§fDuel §8→ §710 s dans ton royaume\n§fVictoire §8→ §7+10 âmes, Force I + Résistance I 90 s\n§fRecharge §8→ §7150 s", "ultimate")],
    "key": key("primary"), "cooldown": 20,
    "hud_render": {"should_render": False},
    "condition": SNEAK(),
    "entity_action": seq(
        {"type": "apoli:raycast", "distance": 10.0, "block": True, "entity": True,
         "shape_type": "collider", "fluid_handling": "none",
         "particle": {"type": "minecraft:sculk_soul"}, "spacing": 0.5,
         "bientity_condition": {"type": "apoli:target_condition", "condition": AND(
             {"type": "apoli:living"},
             is_type(f"type=!#{NS}:unjudgeable,tag=!rvn.judged"))},
         "bientity_action": {"type": "apoli:target_action", "action": cmd("tag @s add rvn.jtarget")}},
        cmd(f"function {NS}:judgment/cast")),
})

# --- crossing : la Traversée ------------------------------------------------------
power("crossing", {
    "type": "apoli:active_self",
    "name": T("rvn.power.crossing.name", "§8Veil Crossing", "§8Traversée du voile"),
    "description": T("rvn.power.crossing.desc",
        "§7§f[Sneak + Secondary]§7 Cross the veil. From the world: costs §f5 carried souls§7 and takes you to your Altar. From the Ashen Reach: brings you back where you left. Cooldown 30 s.",
        "§7§f[Accroupi + Active 2]§7 Passe le voile. Depuis le monde : coûte §f5 âmes portées§7 et te mène à ton Autel. Depuis les Confins : te ramène là où tu étais. Recharge 30 s."),
    "badges": [badge("rvn.badge.crossing", "§8§lASHEN REACH\n§fYour domain §8→ §7a grey wasteland, yours alone\n§fInside §8→ §aRegeneration I§7, no fading\n§fAltar §8→ §7right-click: bank souls, Dominion, build\n§fBed §8→ §7you may respawn in your realm",
                     "§8§lCONFINS CENDRÉS\n§fTon domaine §8→ §7un désert gris, rien qu'à toi\n§fÀ l'intérieur §8→ §aRégénération I§7, pas d'effacement\n§fAutel §8→ §7clic droit : dépôt, Emprise, façonnage\n§fLit §8→ §7tu peux renaître dans ton royaume", "info")],
    "key": {"key": "key.origins.secondary_active", "continuous": False}, "cooldown": 600,
    "hud_render": {"should_render": True, "sprite_location": "apoli:textures/gui/resource_bar.png", "icon_index": 5},
    "condition": AND(SNEAK(), score("rvn.jt", "<=", 0)),
    "entity_action": cmd(f"function {NS}:veil/cross"),
})

# --- altar : clic droit sur l'Autel -------------------------------------------------
power("altar", {
    "type": "apoli:action_on_block_use",
    "hidden": True,
    "condition": IN_REACH,
    "hands": ["main_hand"],
    "block_condition": {"type": "apoli:block", "block": "minecraft:reinforced_deepslate"},
    "action_result": "success",
    "entity_action": cmd(f"function {NS}:altar/open"),
})

# --- reach : bénédiction des Confins ------------------------------------------------
power("reach", {
    "type": "apoli:multiple",
    "hidden": True,
    "regen": {"type": "apoli:action_over_time", "interval": 40, "condition": IN_REACH,
              "entity_action": {"type": "apoli:apply_effect", "effect": {
                  "effect": "minecraft:regeneration", "duration": 60, "amplifier": 0,
                  "is_ambient": True, "show_particles": False, "show_icon": True}}},
})

# ===========================================================================
# 4. Les fonctions
# ===========================================================================

wfn("load", """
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
""")

wfn("tick", """
    # rvn:tick — chaque tick, pour TOUT le monde (#minecraft:tick).
    # Ici seulement ce qui ne dépend pas de l'origine : les cibles d'un Jugement en cours.
    execute as @e[tag=rvn.judged] run function rvn:judgment/judged_tick
    # Les échos (ombres des victimes) et les ombres de la Légion.
    execute as @e[type=minecraft:marker,tag=rvn.echo] at @s run function rvn:echo/tick
    execute as @e[tag=rvn.shadow,tag=!rvn.sunproof] at @s if predicate rvn:daylight run function rvn:legion/sunburn
    # Les serments qui agissent sur les AUTRES joueurs (Veille) : voir rvn:oath/tick.
    function rvn:oath/tick
""")

wfn("tick/player", """
    # rvn:tick/player — chaque tick, en tant que chaque Revenant.
    # Appelée par le pouvoir rvn:core (apoli:action_over_time, interval 1).
    function rvn:vessel/count
    function rvn:anchor/tick
    function rvn:tide/tick
    function rvn:shell/tick
    execute if score @s rvn.jcd matches 1.. run scoreboard players remove @s rvn.jcd 1
    execute if score @s rvn.jt matches 1.. run function rvn:judgment/caster_tick
    execute if dimension rvn:ashen_reach run function rvn:reach/tick
    execute unless dimension rvn:ashen_reach run scoreboard players set @s rvn.rtick 0
    execute unless dimension rvn:ashen_reach run tag @s remove rvn.at_altar
    scoreboard players enable @s rvn.menu
    execute if score @s rvn.menu matches 1.. run function rvn:altar/click
    # Toutes les 10 s : l'anti-farm se détend, la Légion coûte son entretien.
    execute store result score #t rvn.tmp run time query gametime
    scoreboard players set #200 rvn.tmp 200
    scoreboard players operation #t rvn.tmp %= #200 rvn.tmp
    execute if score #t rvn.tmp matches 0 if score @s rvn.reap matches 1.. run scoreboard players remove @s rvn.reap 1
    execute if score #t rvn.tmp matches 0 run function rvn:legion/upkeep
    function rvn:hud/sync
    # Les tags « pont » posés par Apoli (rvn.sun, rvn.possessing) ne valent que pour ce tick.
    tag @s remove rvn.sun
    tag @s remove rvn.possessing
""")

# --- origine ---------------------------------------------------------------
NAMES = ["Vael-Kor", "Ommrath", "Sadruun", "Kethis-Vahl", "Morvane", "Ulgrath",
         "Tzerak", "Nhal-Dur", "Vorrask", "Ishkaal", "Drevun", "Zahrim"]
wfn("origin/gained", f"""
    # rvn:origin/gained — le joueur vient de CHOISIR l'origine Revenant.
    # Appelée par rvn:core (entity_action_gained). En tant que : le joueur.
    function rvn:origin/added
    scoreboard players set @s rvn.anchor 2000
    scoreboard players set @s rvn.souls 0
    scoreboard players set @s rvn.tide 0
    scoreboard players set @s rvn.shell 0
    scoreboard players set @s rvn.jt 0
    scoreboard players set @s rvn.o1 0
    scoreboard players set @s rvn.o2 0
    scoreboard players set @s rvn.o3 0
    scoreboard players set @s rvn.sppend 0
    tag @s remove rvn.l4
    tag @s remove rvn.l5
    tag @s remove rvn.l6
    tag @s remove rvn.l7
    # La faim reste pleine pour toujours (pouvoir rvn:undying) : on la remplit une fois.
    effect give @s minecraft:saturation 1 20 true
    # Le nom d'esprit : un nom tiré au sort parmi {len(NAMES)}.
    execute store result score @s rvn.name run random value 0..{len(NAMES)-1}
    # Départ « au plus bas » : aucune armure offerte. S'effacer ne tue pas, ça renvoie dans les Confins.
    function rvn:origin/welcome
""")
L("rvn.item.husk", "Pyre-blackened Husk", "Carcasse noircie au bûcher")

wfn("origin/added", """
    # rvn:origin/added — le pouvoir est (re)chargé : nouvelle origine OU reconnexion.
    # On donne un identifiant unique au Revenant (sert à placer son domaine dans les Confins).
    execute unless score @s rvn.id matches 1.. run function rvn:origin/new_id
    scoreboard players add @s rvn.emp 0
    scoreboard players add @s rvn.bank 0
    scoreboard players add @s rvn.souls 0
    execute unless score @s rvn.anchor matches 0.. run scoreboard players set @s rvn.anchor 2000
""")

wfn("origin/new_id", """
    # rvn:origin/new_id — distribue 1, 2, 3... au premier Revenant, au deuxième, etc.
    scoreboard players add #next rvn.id 1
    scoreboard players operation @s rvn.id = #next rvn.id
""")

wfn("origin/lost", """
    # rvn:origin/lost — le joueur quitte l'origine. On nettoie ce qui pourrait rester actif.
    # On garde rvn.id / rvn.bank / rvn.emp : s'il revient, son royaume l'attend.
    tag @s remove rvn.at_altar
    tag @s remove rvn.judging
    function rvn:legion/dismiss
    scoreboard players set @s rvn.jt 0
    scoreboard players set @s rvn.tide 0
""")

wfn("origin/respawned", """
    # rvn:origin/respawned — le Revenant réapparaît après sa mort.
    # Une âme qui meurt laisse échapper la moitié de ce qu'elle porte.
    scoreboard players operation @s rvn.souls /= #2 rvn.tmp
    scoreboard players set @s rvn.anchor 2000
    scoreboard players set @s rvn.tide 0
    scoreboard players set @s rvn.shell 0
    # Mort pendant un Jugement : le duel s'arrête (la cible rentrera seule, voir judged_tick).
    scoreboard players set @s rvn.jt 0
    tag @s remove rvn.judging
    effect give @s minecraft:saturation 1 20 true
    tellraw @s [{"translate":"rvn.msg.death","fallback":"Half of the souls you carried slip away. %s remain.","color":"dark_gray","with":[{"score":{"name":"@s","objective":"rvn.souls"},"color":"dark_aqua"}]}]
""")
L("rvn.msg.death", "Half of the souls you carried slip away. %s remain.", "La moitié des âmes que tu portais s'échappe. Il en reste %s.")

name_lines = "\n".join(
    f'    execute if score @s rvn.name matches {i} run tellraw @s [{{"text":"  {n}","color":"dark_aqua","bold":true}}]'
    for i, n in enumerate(NAMES))
wfn("origin/welcome", f"""
    # rvn:origin/welcome — message d'accueil et nom d'esprit.
    tellraw @s ["",{{"text":"\\n☠ ","color":"dark_gray"}},{{"translate":"rvn.msg.welcome1","fallback":"The grey had no feast hall. You refused to fade.","color":"gray","italic":true}}]
    tellraw @s [{{"translate":"rvn.msg.welcome2","fallback":"Your living name is ash. The dead will call you:","color":"gray"}}]
{name_lines}
    tellraw @s [{{"translate":"rvn.msg.welcome3","fallback":"Put on the husk of iron, or fade. Sneak + secondary power: cross the veil.","color":"dark_gray"}}]
    playsound minecraft:ambient.soul_sand_valley.mood player @s ~ ~ ~ 1 0.6
""")
L("rvn.msg.welcome1", "The grey had no feast hall. You refused to fade.", "Le gris n'avait pas de salle de festin. Tu as refusé de t'effacer.")
L("rvn.msg.welcome2", "Your living name is ash. The dead will call you:", "Ton nom de vivant n'est plus que cendre. Les morts t'appelleront :")
L("rvn.msg.welcome3", "Put on the husk of iron, or fade. Sneak + secondary power: cross the veil.", "Revêts la carcasse de fer, ou efface-toi. Accroupi + pouvoir secondaire : passer le voile.")

# --- Enveloppe -----------------------------------------------------------------
wfn("vessel/count", """
    # rvn:vessel/count — compte les pièces d'armure en métal portées (tag d'objets #rvn:vessel).
    # « execute if items » (1.20.5+) teste un emplacement précis sans lire de NBT.
    scoreboard players operation @s rvn.vprev = @s rvn.vessel
    scoreboard players set @s rvn.vessel 0
    execute if items entity @s armor.head #rvn:vessel run scoreboard players add @s rvn.vessel 1
    execute if items entity @s armor.chest #rvn:vessel run scoreboard players add @s rvn.vessel 1
    execute if items entity @s armor.legs #rvn:vessel run scoreboard players add @s rvn.vessel 1
    execute if items entity @s armor.feet #rvn:vessel run scoreboard players add @s rvn.vessel 1
    # Passage à l'état d'Ombre, ou retour dans un corps : un son et un mot.
    execute if score @s rvn.vessel matches 0 unless score @s rvn.vprev matches 0 run function rvn:vessel/to_shade
    execute if score @s rvn.vprev matches 0 unless score @s rvn.vessel matches 0 run function rvn:vessel/to_body
""")
wfn("vessel/to_shade", """
    # rvn:vessel/to_shade — on vient de retirer la dernière pièce.
    playsound minecraft:particle.soul_escape player @a ~ ~ ~ 1 0.6
    title @s actionbar {"translate":"rvn.msg.shade","fallback":"You are only a Shade now. Find iron.","color":"aqua"}
""")
wfn("vessel/to_body", """
    # rvn:vessel/to_body — l'âme reprend corps dans le métal.
    playsound minecraft:item.armor.equip_iron player @a ~ ~ ~ 1 0.5
    title @s actionbar {"translate":"rvn.msg.body","fallback":"The iron takes your weight again.","color":"gray"}
""")
L("rvn.msg.shade", "You are only a Shade now. Find iron.", "Tu n'es plus qu'une Ombre. Trouve du fer.")
L("rvn.msg.body", "The iron takes your weight again.", "Le fer reprend ton poids.")

# --- Ancrage ------------------------------------------------------------------
wfn("anchor/tick", """
    # rvn:anchor/tick — l'Ancrage, de 0 à 2000 (2000 = 100 %, 20 points = 1 %).
    # Ombre : -1 tous les 2 ticks (= -0,5 %/s, 200 s de marge), +2/tick de plus au soleil (≈ -2,5 %/s).
    # Armure ou royaume : +2/tick. Possession (tag rvn.possessing posé par rvn:core) : rien ne bouge.
    # Nœud « Ancrage profond » (tag rvn.p_deep) : jamais de perte hors du soleil.
    execute if entity @s[tag=rvn.possessing] run return 0
    execute if dimension rvn:ashen_reach run return run function rvn:anchor/regen
    execute if score @s rvn.vessel matches 1.. run return run function rvn:anchor/regen
    execute store result score #t rvn.tmp run time query gametime
    scoreboard players operation #t rvn.tmp %= #2 rvn.tmp
    execute if score #t rvn.tmp matches 0 unless entity @s[tag=rvn.p_deep] run scoreboard players remove @s rvn.anchor 1
    execute if entity @s[tag=rvn.sun] run scoreboard players remove @s rvn.anchor 2
    execute if score @s rvn.anchor matches ..0 run function rvn:anchor/torn
""")
wfn("anchor/regen", """
    # rvn:anchor/regen — l'Ancrage remonte, plafonné à 2000.
    scoreboard players add @s rvn.anchor 2
    execute if score @s rvn.anchor matches 2001.. run scoreboard players set @s rvn.anchor 2000
""")
wfn("anchor/torn", """
    # rvn:anchor/torn — l'Ombre s'est effacée : elle est arrachée au monde.
    scoreboard players set @s rvn.anchor 600
    effect give @s minecraft:weakness 30 0
    effect give @s minecraft:darkness 3 0 true
    title @s title {"translate":"rvn.msg.torn","fallback":"Torn from the world","color":"dark_aqua"}
    function rvn:veil/enter
""")
L("rvn.msg.torn", "Torn from the world", "Arraché au monde")

# --- Âmes ---------------------------------------------------------------------
wfn("souls/gain", """
    # rvn:souls/gain {n} — ajoute n âmes portées. Fonction « macro » : les lignes en $ reçoivent $(n).
    # Appelée par le pouvoir rvn:souls (apoli:self_action_on_kill).
    # Anti-farm (règle R5) : au-delà de 30 petites âmes récentes, 2 chances sur 3 de n'avoir rien.
    # rvn.reap redescend de 1 toutes les 10 s (voir tick/player).
    $execute if score #one rvn.tmp matches $(n) run scoreboard players add @s rvn.reap 1
    $execute if score #one rvn.tmp matches $(n) if score @s rvn.reap matches 31.. store result score #r rvn.tmp run random value 0..2
    $execute if score #one rvn.tmp matches $(n) if score @s rvn.reap matches 31.. unless score #r rvn.tmp matches 0 run return run title @s actionbar {"translate":"rvn.msg.stale","fallback":"These souls are thin and worn. Hunt elsewhere.","color":"dark_gray"}
    $scoreboard players add @s rvn.souls $(n)
    # Nœud « Moisson nocturne » : +1 âme la nuit.
    execute if entity @s[tag=rvn.p_night] if predicate rvn:night run scoreboard players add @s rvn.souls 1
    # Dernier Règne (Emprise 5) : en Forteresse, chaque âme compte double.
    $execute if score @s rvn.emp matches 5.. if score @s rvn.vessel matches 4 run scoreboard players add @s rvn.souls $(n)
    function rvn:souls/clamp
""")
wfn("souls/clamp", """
    # rvn:souls/clamp — limite portée = 50 + 50 × Emprise. Le surplus s'échappe.
    scoreboard players operation @s rvn.cap = @s rvn.emp
    scoreboard players add @s rvn.cap 1
    scoreboard players set #50 rvn.tmp 50
    scoreboard players operation @s rvn.cap *= #50 rvn.tmp
    execute if score @s rvn.souls > @s rvn.cap run title @s actionbar {"translate":"rvn.msg.full","fallback":"You cannot carry more souls. Bank them at your Altar.","color":"dark_aqua"}
    execute if score @s rvn.souls > @s rvn.cap run scoreboard players operation @s rvn.souls = @s rvn.cap
""")
L("rvn.msg.full", "You cannot carry more souls. Bank them at your Altar.", "Tu ne peux plus porter d'âmes. Dépose-les à ton Autel.")

# --- Marée funèbre ---------------------------------------------------------------
wfn("tide/hit", """
    # rvn:tide/hit — un coup porté : +1 charge (max 3) pendant 4 s, et la Carapace se remplit.
    # Appelée par rvn:dark_tide (apoli:self_action_on_hit).
    scoreboard players add @s rvn.tide 1
    execute if score @s rvn.tide matches 4.. run scoreboard players set @s rvn.tide 3
    scoreboard players set @s rvn.tidet 80
    # Carapace (nœud de la Voie du Fer) : +1,5 PV de réserve par coup, ×2 avec la clé « Indestructible ».
    execute if entity @s[tag=rvn.p_shell] run scoreboard players add @s rvn.shell 15
    execute if entity @s[tag=rvn.p_indes] run scoreboard players add @s rvn.shell 15
    execute unless entity @s[tag=rvn.p_indes] if score @s rvn.shell matches 81.. run scoreboard players set @s rvn.shell 80
    execute if score @s rvn.shell matches 161.. run scoreboard players set @s rvn.shell 160
""")
wfn("tide/tick", """
    # rvn:tide/tick — décompte des charges et aura à 3 charges.
    execute if score @s rvn.tidet matches 1.. run scoreboard players remove @s rvn.tidet 1
    execute if score @s rvn.tidet matches 0 run scoreboard players set @s rvn.tide 0
    execute unless score @s rvn.tide matches 3 run return 0
    effect give @s minecraft:speed 1 0 true
    particle minecraft:ash ~ ~1 ~ 1.6 0.6 1.6 0 6
    # Une fois par seconde (le temps du monde modulo 20) : l'aura blesse.
    execute store result score #t rvn.tmp run time query gametime
    scoreboard players operation #t rvn.tmp %= #20 rvn.tmp
    execute unless score #t rvn.tmp matches 0 run return 0
    tag @s add rvn.caster
    execute if score @s rvn.emp matches 5.. as @e[type=#rvn:hostile,distance=..6] run damage @s 1 rvn:soul by @p[tag=rvn.caster]
    execute unless score @s rvn.emp matches 5.. as @e[type=#rvn:hostile,distance=..4] run damage @s 1 rvn:soul by @p[tag=rvn.caster]
    tag @s remove rvn.caster
    particle minecraft:sculk_soul ~ ~0.2 ~ 2 0.1 2 0.01 12
""")

# --- Écrasement -------------------------------------------------------------------
wfn("smash/resolve", """
    # rvn:smash/resolve — le rayon d'Apoli a tagué les cibles (rvn.smash_hit). On compte et on frappe.
    # Dégâts ×10 pour garder une décimale : 50 + 10 × Emprise ; ×1,5 si une seule cible.
    execute store result score #n rvn.tmp if entity @e[tag=rvn.smash_hit]
    scoreboard players operation #d rvn.tmp = @s rvn.emp
    scoreboard players set #10 rvn.tmp 10
    scoreboard players operation #d rvn.tmp *= #10 rvn.tmp
    scoreboard players add #d rvn.tmp 50
    execute if score #n rvn.tmp matches 1 run scoreboard players set #3 rvn.tmp 3
    execute if score #n rvn.tmp matches 1 run scoreboard players operation #d rvn.tmp *= #3 rvn.tmp
    execute if score #n rvn.tmp matches 1 run scoreboard players operation #d rvn.tmp /= #2 rvn.tmp
    execute store result storage rvn:tmp smash.d float 0.1 run scoreboard players get #d rvn.tmp
    function rvn:smash/hit with storage rvn:tmp smash
    execute if score #n rvn.tmp matches 1.. run function rvn:tide/hit
    execute as @e[tag=rvn.smash_hit] at @s run particle minecraft:sweep_attack ~ ~1 ~ 0 0 0 0 1
    tag @e[tag=rvn.smash_hit] remove rvn.smash_hit
    tag @s remove rvn.caster
""")
wfn("smash/hit", """
    # rvn:smash/hit {d} — inflige d dégâts d'âme à chaque cible marquée, au nom du lanceur.
    $execute as @e[tag=rvn.smash_hit] run damage @s $(d) rvn:soul by @p[tag=rvn.caster]
""")

# --- Carapace -----------------------------------------------------------------------
wfn("shell/press", """
    # rvn:shell/press — touche Active 2 (sans s'accroupir). Deux usages selon la fenêtre.
    execute if score @s rvn.shellt matches 1.. run return run function rvn:shell/release
    execute if score @s rvn.shellcd matches 1.. run return run title @s actionbar {"translate":"rvn.msg.shell_cd","fallback":"The Shell is still mending.","color":"dark_gray"}
    execute if score @s rvn.shell matches ..9 run return run title @s actionbar {"translate":"rvn.msg.shell_empty","fallback":"Not enough sighs stored. Strike first.","color":"dark_gray"}
    function rvn:shell/raise
""")
wfn("shell/raise", """
    # rvn:shell/raise — la réserve devient de l'absorption (4 PV par niveau d'effet) pendant 4 s.
    effect clear @s minecraft:absorption
    execute if score @s rvn.shell matches ..40 run effect give @s minecraft:absorption 4 0
    execute if score @s rvn.shell matches 41..80 run effect give @s minecraft:absorption 4 1
    execute if score @s rvn.shell matches 81..120 run effect give @s minecraft:absorption 4 2
    execute if score @s rvn.shell matches 121.. run effect give @s minecraft:absorption 4 3
    scoreboard players set @s rvn.shell 0
    scoreboard players set @s rvn.shellt 80
    playsound minecraft:item.armor.equip_netherite player @a ~ ~ ~ 1 0.6
    particle minecraft:sculk_soul ~ ~1 ~ 0.5 0.8 0.5 0.02 20
""")
wfn("shell/release", """
    # rvn:shell/release — rappui pendant la fenêtre : ce qui reste d'absorption devient du soin.
    # On LIT l'absorption restante du joueur (lecture permise, écriture interdite sur un joueur).
    execute store result score #a rvn.tmp run data get entity @s AbsorptionAmount
    effect clear @s minecraft:absorption
    execute if score #a rvn.tmp matches 4.. run effect give @s minecraft:instant_health 1 0 true
    execute if score #a rvn.tmp matches 1..3 run effect give @s minecraft:regeneration 3 1 true
    scoreboard players set @s rvn.shellt 0
    scoreboard players set @s rvn.shellcd 240
    playsound minecraft:block.respawn_anchor.deplete player @a ~ ~ ~ 1 1.4
    particle minecraft:soul ~ ~1 ~ 0.4 0.6 0.4 0.03 12
""")
wfn("shell/tick", """
    # rvn:shell/tick — fenêtre de 4 s et recharge de 12 s.
    execute if score @s rvn.shellcd matches 1.. run scoreboard players remove @s rvn.shellcd 1
    execute if score @s rvn.shellt matches 1.. run scoreboard players remove @s rvn.shellt 1
    execute if score @s rvn.shellt matches 1 run scoreboard players set @s rvn.shellcd 240
""")
L("rvn.msg.shell_cd", "The Shell is still mending.", "La Carapace se reforme encore.")
L("rvn.msg.shell_empty", "Not enough sighs stored. Strike first.", "Pas assez de soupirs en réserve. Frappe d'abord.")

# Coups reçus : +0,5 dans la réserve (on l'ajoute au pouvoir shell via un second fichier caché).
power("shell_fill", {
    "type": "apoli:self_action_when_hit", "hidden": True,
    "entity_action": cmd("scoreboard players add @s rvn.shell 5"),
})

# --- Traversée ------------------------------------------------------------------------
wfn("veil/cross", """
    # rvn:veil/cross — Accroupi + Active 2. Dans les Confins : on rentre. Ailleurs : on part (5 âmes).
    # Gratuit dans une vallée des âmes (le voile y est mince) ou avec le nœud « Voile mince ».
    execute if dimension rvn:ashen_reach run return run function rvn:breach/menu
    execute if predicate rvn:soul_valley run return run function rvn:veil/enter
    execute if entity @s[tag=rvn.p_veil] run return run function rvn:veil/enter
    execute if score @s rvn.souls matches ..4 run return run title @s actionbar {"translate":"rvn.msg.cross_cost","fallback":"Crossing the veil costs 5 carried souls.","color":"dark_gray"}
    scoreboard players remove @s rvn.souls 5
    function rvn:veil/enter
""")
L("rvn.msg.cross_cost", "Crossing the veil costs 5 carried souls.", "Passer le voile coûte 5 âmes portées.")

wfn("veil/enter", """
    # rvn:veil/enter — mémorise où l'on était, puis part vers son domaine.
    # Le point de retour est rangé dans le stockage rvn:ret sous la clé p<id> (une par Revenant).
    execute store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
    function rvn:veil/save with storage rvn:tmp id
    function rvn:veil/to_domain
""")
wfn("veil/save", """
    # rvn:veil/save {id} — copie la dimension et la position du joueur (NBT « Dimension » et « Pos »).
    $data modify storage rvn:ret p$(id).dim set from entity @s Dimension
    $data modify storage rvn:ret p$(id).x set from entity @s Pos[0]
    $data modify storage rvn:ret p$(id).y set from entity @s Pos[1]
    $data modify storage rvn:ret p$(id).z set from entity @s Pos[2]
""")
wfn("veil/to_domain", """
    # rvn:veil/to_domain — téléporte devant l'Autel. Domaine n°id : x = id × 4096, z = 0.
    execute store result storage rvn:tmp dom.x int 4096 run scoreboard players get @s rvn.id
    function rvn:veil/to_domain_m with storage rvn:tmp dom
    scoreboard players set @s rvn.rtick 0
    playsound minecraft:ambient.soul_sand_valley.additions player @s ~ ~ ~ 1 0.5
    effect give @s minecraft:darkness 2 0 true
""")
wfn("veil/to_domain_m", """
    # rvn:veil/to_domain_m {x}
    $execute in rvn:ashen_reach run tp @s $(x).5 35 4.5 180 0
""")
wfn("veil/back", """
    # rvn:veil/back — retour au point mémorisé (ou au spawn du monde si rien n'est mémorisé).
    execute store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
    function rvn:veil/back_m with storage rvn:tmp id
""")
wfn("veil/back_m", """
    # rvn:veil/back_m {id} — macro en deux temps : on choisit la clé p<id>, puis on lit son contenu.
    $execute unless data storage rvn:ret p$(id).dim run return run function rvn:veil/to_spawn
    $function rvn:veil/tp with storage rvn:ret p$(id)
""")
wfn("veil/tp", """
    # rvn:veil/tp {dim, x, y, z}
    $execute in $(dim) run tp @s $(x) $(y) $(z)
    playsound minecraft:particle.soul_escape player @a ~ ~ ~ 1 0.5
""")
wfn("veil/to_spawn", """
    # rvn:veil/to_spawn — secours : aucun point de retour connu.
    execute in minecraft:overworld run tp @s 0 200 0
    effect give @s minecraft:slow_falling 20 0
""")

# --- Les Confins ----------------------------------------------------------------------
wfn("reach/tick", """
    # rvn:reach/tick — chaque tick, quand le Revenant est dans les Confins.
    scoreboard players add @s rvn.rtick 1
    # On attend 10 ticks que les chunks autour du joueur soient chargés avant de construire.
    execute if score @s rvn.rtick matches 10 unless entity @s[tag=rvn.altar_built] run function rvn:domain/build {w:"altar"}
    execute if entity @s[predicate=rvn:sneaking] if block ~ ~-1 ~ minecraft:gilded_blackstone run function rvn:domain/throne_sit
    execute unless entity @s[predicate=rvn:sneaking] run scoreboard players set @s rvn.throne 0
""")
wfn("domain/build_m", """
    # rvn:domain/build_m {x, w}
    $execute in rvn:ashen_reach positioned $(x) 34 0 run function rvn:domain/w/$(w)
""")
wfn("domain/w/altar", """
    # Ouvrage : l'Autel. Une dalle 9×9 de pierre noire polie, l'autel (deepslate renforcée) au centre.
    fill ~-4 ~ ~-4 ~4 ~ ~4 minecraft:polished_blackstone
    fill ~-3 ~ ~-3 ~3 ~ ~3 minecraft:polished_blackstone_bricks
    setblock ~ ~1 ~ minecraft:reinforced_deepslate
    setblock ~-4 ~1 ~-4 minecraft:soul_lantern
    setblock ~4 ~1 ~-4 minecraft:soul_lantern
    setblock ~-4 ~1 ~4 minecraft:soul_lantern
    setblock ~4 ~1 ~4 minecraft:soul_lantern
    tag @a[tag=rvn.building] add rvn.altar_built
    particle minecraft:sculk_soul ~ ~2 ~ 2 1 2 0.02 80 force
""")
wfn("domain/w/pillars", """
    # Ouvrage : Piliers funéraires — quatre colonnes de basalte coiffées de feu d'âme.
    fill ~-7 ~1 ~-7 ~-7 ~5 ~-7 minecraft:polished_basalt
    fill ~7 ~1 ~-7 ~7 ~5 ~-7 minecraft:polished_basalt
    fill ~-7 ~1 ~7 ~-7 ~5 ~7 minecraft:polished_basalt
    fill ~7 ~1 ~7 ~7 ~5 ~7 minecraft:polished_basalt
    setblock ~-7 ~6 ~-7 minecraft:soul_campfire
    setblock ~7 ~6 ~-7 minecraft:soul_campfire
    setblock ~-7 ~6 ~7 minecraft:soul_campfire
    setblock ~7 ~6 ~7 minecraft:soul_campfire
""")
wfn("domain/w/ring", """
    # Ouvrage : Cercle du Jugement — l'arène, 24 blocs au sud de l'Autel (z = 24).
    fill ~-6 ~ ~18 ~6 ~ ~30 minecraft:smooth_basalt
    fill ~-5 ~ ~19 ~5 ~ ~29 minecraft:soul_soil
    fill ~-6 ~1 ~18 ~6 ~1 ~18 minecraft:blackstone_wall
    fill ~-6 ~1 ~30 ~6 ~1 ~30 minecraft:blackstone_wall
    fill ~-6 ~1 ~18 ~-6 ~1 ~30 minecraft:blackstone_wall
    fill ~6 ~1 ~18 ~6 ~1 ~30 minecraft:blackstone_wall
    setblock ~ ~1 ~18 minecraft:air
    setblock ~-6 ~2 ~18 minecraft:soul_lantern
    setblock ~6 ~2 ~18 minecraft:soul_lantern
    setblock ~-6 ~2 ~30 minecraft:soul_lantern
    setblock ~6 ~2 ~30 minecraft:soul_lantern
""")
wfn("domain/w/walls", """
    # Ouvrage : Remparts — un mur de pierre noire de 31×31 (le Cercle du Jugement reste dehors, au sud).
    fill ~-15 ~1 ~-15 ~15 ~4 ~-15 minecraft:blackstone_bricks
    fill ~-15 ~1 ~15 ~15 ~4 ~15 minecraft:blackstone_bricks
    fill ~-15 ~1 ~-15 ~-15 ~4 ~15 minecraft:blackstone_bricks
    fill ~15 ~1 ~-15 ~15 ~4 ~15 minecraft:blackstone_bricks
    fill ~-1 ~1 ~15 ~1 ~3 ~15 minecraft:air
    fill ~-15 ~5 ~-15 ~15 ~5 ~-15 minecraft:blackstone_wall
    fill ~-15 ~5 ~15 ~15 ~5 ~15 minecraft:blackstone_wall
    fill ~-15 ~5 ~-15 ~-15 ~5 ~15 minecraft:blackstone_wall
    fill ~15 ~5 ~-15 ~15 ~5 ~15 minecraft:blackstone_wall
    fill ~-1 ~5 ~15 ~1 ~5 ~15 minecraft:air
""")
wfn("domain/w/throne", """
    # Ouvrage : Trône — face à l'Autel, au nord (z = -4). Assise : pierre noire dorée.
    fill ~-2 ~1 ~-6 ~2 ~1 ~-5 minecraft:polished_blackstone_bricks
    setblock ~ ~1 ~-4 minecraft:gilded_blackstone
    setblock ~ ~2 ~-5 minecraft:polished_blackstone_bricks
    setblock ~ ~3 ~-5 minecraft:polished_blackstone_bricks
    setblock ~ ~4 ~-5 minecraft:chiseled_polished_blackstone
    setblock ~-1 ~2 ~-4 minecraft:polished_blackstone_stairs[facing=east]
    setblock ~1 ~2 ~-4 minecraft:polished_blackstone_stairs[facing=west]
    setblock ~-1 ~2 ~-5 minecraft:soul_lantern
    setblock ~1 ~2 ~-5 minecraft:soul_lantern
""")
wfn("domain/throne_sit", """
    # rvn:domain/throne_sit — accroupi sur l'assise du trône : 3 s, puis toute la vie revient.
    scoreboard players add @s rvn.throne 1
    execute if score @s rvn.throne matches 60 run effect give @s minecraft:instant_health 1 3 true
    execute if score @s rvn.throne matches 60 run playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 1 0.5
    execute if score @s rvn.throne matches 60 run particle minecraft:soul_fire_flame ~ ~1 ~ 0.4 0.8 0.4 0.02 30
    execute if score @s rvn.throne matches 61.. run scoreboard players set @s rvn.throne 1200
""")

# --- L'Autel : menu --------------------------------------------------------------------
wfn("altar/open", """
    # rvn:altar/open — clic droit sur la deepslate renforcée des Confins (pouvoir rvn:altar).
    # Le tag rvn.at_altar autorise les clics du menu tant qu'on reste dans les Confins.
    tag @s add rvn.at_altar
    playsound minecraft:block.respawn_anchor.set_spawn player @s ~ ~ ~ 0.6 0.5
    function rvn:altar/menu
""")
MENU = [
    ("rvn.menu.deposit", "[Bank all souls]", "[Déposer toutes les âmes]", 1, "dark_aqua"),
    ("rvn.menu.raise", "[Raise Dominion]", "[Élever l'Emprise]", 2, "gold"),
    ("rvn.menu.pillars", "[Funeral Pillars · 20]", "[Piliers funéraires · 20]", 11, "gray"),
    ("rvn.menu.ring", "[Circle of Judgment · 40]", "[Cercle du Jugement · 40]", 12, "gray"),
    ("rvn.menu.walls", "[Ramparts · 80]", "[Remparts · 80]", 13, "gray"),
    ("rvn.menu.throne", "[Throne · 150]", "[Trône · 150]", 14, "gray"),
    ("rvn.menu.f_head", "[Infuse helmet · 30]", "[Imprégner le heaume · 30]", 21, "aqua"),
    ("rvn.menu.f_chest", "[Infuse chestplate · 30]", "[Imprégner le plastron · 30]", 22, "aqua"),
    ("rvn.menu.f_legs", "[Infuse leggings · 30]", "[Imprégner les jambières · 30]", 23, "aqua"),
    ("rvn.menu.f_feet", "[Infuse boots · 30]", "[Imprégner les bottes · 30]", 24, "aqua"),
    ("rvn.menu.ossuary", "[Ossuary: your shadows]", "[Ossuaire : tes ombres]", 31, "dark_purple"),
    ("rvn.menu.renounce", "[Renounce your oath · 100]", "[Renier ton serment · 100]", 41, "red"),
]
def btn(k, en, fr, v, col):
    L(k, en, fr)
    return ('{"translate":"%s","fallback":"%s","color":"%s","clickEvent":{"action":"run_command","value":"/trigger rvn.menu set %d"}}'
            % (k, en, col, v))
B = {m[3]: btn(*m) for m in MENU}
wfn("altar/menu", f"""
    # rvn:altar/menu — le menu de l'Autel, en texte cliquable dans le chat.
    # Chaque bouton lance « /trigger rvn.menu set N » (les joueurs non-op peuvent utiliser /trigger).
    tellraw @s ["\\n",{{"text":"☠ ","color":"dark_gray"}},{{"translate":"rvn.menu.title","fallback":"ALTAR OF THE ASHEN REACH","color":"gray","bold":true}}]
    tellraw @s [{{"translate":"rvn.menu.state","fallback":"Carried: %s · Banked: %s · Dominion: %s/5","color":"dark_gray","with":[{{"score":{{"name":"@s","objective":"rvn.souls"}},"color":"dark_aqua"}},{{"score":{{"name":"@s","objective":"rvn.bank"}},"color":"aqua"}},{{"score":{{"name":"@s","objective":"rvn.emp"}},"color":"gold"}}]}}]
    tellraw @s [{B[1]},"  ",{B[2]}]
    tellraw @s [{{"translate":"rvn.menu.costs","fallback":"Dominion costs: 30 · 100 · 250 · 600 · 1200 banked souls","color":"dark_gray","italic":true}}]
    tellraw @s [{{"translate":"rvn.menu.build","fallback":"Shape the realm: ","color":"gray"}},{B[11]}," ",{B[12]}]
    execute unless entity @s[tag=rvn.p_throne] run tellraw @s ["  ",{B[13]}]
    execute if entity @s[tag=rvn.p_throne] run tellraw @s ["  ",{B[13]}," ",{B[14]}]
    execute if entity @s[tag=rvn.p_forge] run tellraw @s [{{"translate":"rvn.menu.forge","fallback":"Forge of the Vessel: ","color":"gray"}},{B[21]}," ",{B[22]}]
    execute if entity @s[tag=rvn.p_forge] run tellraw @s ["  ",{B[23]}," ",{B[24]}]
    tellraw @s [{B[31]}]
    execute if score @s rvn.emp matches 2.. unless entity @s[tag=rvn.oathed] run tellraw @s {{"translate":"rvn.menu.threshold","fallback":"The Threshold is open: press K and swear an oath.","color":"gold","italic":true}}
    execute if entity @s[tag=rvn.oathed] run tellraw @s [{B[41]}]
    tellraw @s [{{"translate":"rvn.menu.whisper","fallback":"[Whisper your name to the living] (20 banked)","color":"dark_aqua","clickEvent":{{"action":"run_command","value":"/trigger rvn.menu set 73"}},"hoverEvent":{{"action":"show_text","contents":{{"translate":"rvn.menu.whisper_h","fallback":"Half of your true name, breathed to every living player. Whoever calls it right is bound by a pact; whoever calls it wrong owes you their soul."}}}}}}]
    function rvn:breach/menu
""")
L("rvn.menu.whisper", "[Whisper your name to the living] (20 banked)", "[Murmurer ton nom aux vivants] (20 déposées)")
L("rvn.menu.whisper_h", "Half of your true name, breathed to every living player. Whoever calls it right is bound by a pact; whoever calls it wrong owes you their soul.",
  "La moitié de ton vrai nom, soufflée à tous les vivants. Qui l'appelle juste est lié par un pacte ; qui se trompe te doit son âme.")
L("rvn.menu.threshold", "The Threshold is open: press K and swear an oath.", "Le Seuil est ouvert : touche K, et prête serment.")
L("rvn.menu.title", "ALTAR OF THE ASHEN REACH", "AUTEL DES CONFINS CENDRÉS")
L("rvn.menu.state", "Carried: %s · Banked: %s · Dominion: %s/5", "Portées : %s · Déposées : %s · Emprise : %s/5")
L("rvn.menu.costs", "Dominion costs: 30 · 100 · 250 · 600 · 1200 banked souls", "Coûts d'Emprise : 30 · 100 · 250 · 600 · 1200 âmes déposées")
L("rvn.menu.build", "Shape the realm: ", "Façonner le royaume : ")
L("rvn.menu.forge", "Forge of the Vessel: ", "Forge de l'enveloppe : ")

wfn("altar/click", """
    # rvn:altar/click — un bouton du menu a été cliqué (score rvn.menu = numéro du bouton).
    # Sécurité : seulement si l'on vient d'ouvrir l'Autel et qu'on est toujours dans les Confins.
    # (Les boutons de la Brèche, 61 à 64, marchent partout dans les Confins : rvn_spirit.py.)
    execute if score @s rvn.menu matches 61..64 if dimension rvn:ashen_reach run return run function rvn:breach/click
    execute if score @s rvn.menu matches 71..72 run return run function rvn:call/answer
    execute unless entity @s[tag=rvn.at_altar] run tellraw @s {"translate":"rvn.msg.no_altar","fallback":"Only at your Altar, in the Ashen Reach.","color":"dark_gray"}
    execute if entity @s[tag=rvn.at_altar] run function rvn:altar/do
    scoreboard players set @s rvn.menu 0
""")
L("rvn.msg.no_altar", "Only at your Altar, in the Ashen Reach.", "Seulement à ton Autel, dans les Confins Cendrés.")

wfn("altar/do", """
    # rvn:altar/do — aiguillage selon le bouton.
    execute if score @s rvn.menu matches 1 run function rvn:altar/deposit
    execute if score @s rvn.menu matches 2 run function rvn:altar/raise
    execute if score @s rvn.menu matches 11 run function rvn:altar/shape {w:"pillars",cost:20}
    execute if score @s rvn.menu matches 12 run function rvn:altar/shape {w:"ring",cost:40}
    execute if score @s rvn.menu matches 13 run function rvn:altar/shape {w:"walls",cost:80}
    execute if score @s rvn.menu matches 14 if entity @s[tag=rvn.p_throne] run function rvn:altar/shape {w:"throne",cost:150}
    execute if score @s rvn.menu matches 21 if entity @s[tag=rvn.p_forge] run function rvn:altar/forge {slot:"head"}
    execute if score @s rvn.menu matches 22 if entity @s[tag=rvn.p_forge] run function rvn:altar/forge {slot:"chest"}
    execute if score @s rvn.menu matches 23 if entity @s[tag=rvn.p_forge] run function rvn:altar/forge {slot:"legs"}
    execute if score @s rvn.menu matches 24 if entity @s[tag=rvn.p_forge] run function rvn:altar/forge {slot:"feet"}
    execute if score @s rvn.menu matches 41 if entity @s[tag=rvn.oathed] run function rvn:oath/renounce
    execute if score @s rvn.menu matches 31 run function rvn:legion/ossuary
    execute if score @s rvn.menu matches 73 run function rvn:call/whisper
""")
wfn("altar/deposit", """
    # rvn:altar/deposit — les âmes portées passent dans la réserve sûre (rvn.bank).
    scoreboard players operation @s rvn.bank += @s rvn.souls
    scoreboard players set @s rvn.souls 0
    playsound minecraft:particle.soul_escape player @s ~ ~ ~ 1 0.6
    particle minecraft:sculk_soul ~ ~1 ~ 0.5 0.5 0.5 0.05 30
    function rvn:altar/menu
""")
COSTS = [30, 100, 250, 600, 1200]
TITLES = [("Ash Lord", "Seigneur de cendres"), ("Jailer", "Geôlier"), ("Judge", "Juge"),
          ("Soulsmith", "Forgeron d'âmes"), ("Final Reign", "Dernier Règne")]
raise_lines = "\n".join(
    f"    execute if score @s rvn.emp matches {i} if score @s rvn.bank matches {c}.. run return run function rvn:altar/raise_do {{cost:{c}}}"
    for i, c in enumerate(COSTS))
wfn("altar/raise", f"""
    # rvn:altar/raise — paie le palier suivant avec les âmes déposées.
    # « return run » arrête la fonction dès qu'une ligne a réussi (sinon on monterait de 2 paliers).
    execute if score @s rvn.emp matches 5.. run return run tellraw @s {{"translate":"rvn.msg.max","fallback":"Your Dominion is absolute.","color":"gold"}}
{raise_lines}
    tellraw @s {{"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}}
""")
L("rvn.msg.max", "Your Dominion is absolute.", "Ton Emprise est absolue.")
L("rvn.msg.poor", "Not enough banked souls.", "Pas assez d'âmes déposées.")
title_lines = "\n".join(
    f'    execute if score @s rvn.emp matches {i+1} run title @s subtitle {{"translate":"rvn.tier.{i+1}","fallback":"{en}","color":"gold"}}'
    for i, (en, fr) in enumerate(TITLES))
for i, (en, fr) in enumerate(TITLES):
    L(f"rvn.tier.{i+1}", en, fr)
wfn("altar/raise_do", f"""
    # rvn:altar/raise_do {{cost}}
    $scoreboard players remove @s rvn.bank $(cost)
    scoreboard players add @s rvn.emp 1
    # Chaque palier donne 2 points de Voie (versés par le pouvoir rvn:skill_points).
    scoreboard players add @s rvn.sppend 2
    # Palier 2 : le Seuil s'ouvre, le Revenant peut prêter serment (rvn_oath.py).
    execute if score @s rvn.emp matches 2 unless entity @s[tag=rvn.oathed] run function rvn:oath/threshold
{title_lines}
    title @s title {{"translate":"rvn.msg.dominion","fallback":"Dominion","color":"gray"}}
    playsound minecraft:block.end_portal.spawn player @s ~ ~ ~ 0.5 0.6
    particle minecraft:soul_fire_flame ~ ~1 ~ 1 1 1 0.05 60
    function rvn:altar/menu
""")
L("rvn.msg.dominion", "Dominion", "Emprise")

wfn("altar/shape", """
    # rvn:altar/shape {w, cost} — façonne un ouvrage du royaume (une seule fois chacun : tag rvn.b_<w>).
    $execute if entity @s[tag=rvn.b_$(w)] run return run tellraw @s {"translate":"rvn.msg.built","fallback":"Already raised.","color":"dark_gray"}
    $execute unless score @s rvn.bank matches $(cost).. run return run tellraw @s {"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}
    $scoreboard players remove @s rvn.bank $(cost)
    $tag @s add rvn.b_$(w)
    $function rvn:domain/build {w:"$(w)"}
    playsound minecraft:block.sculk_shrieker.shriek player @s ~ ~ ~ 0.6 0.5
    function rvn:altar/menu
""")
L("rvn.msg.built", "Already raised.", "Déjà érigé.")

wfn("altar/forge", """
    # rvn:altar/forge {slot} — Emprise 4 : imprègne la pièce portée (modificateur d'objet rvn:infuse_<slot>).
    # La marque custom_data {rvn_infused:1b} empêche d'imprégner deux fois la même pièce.
    $execute unless items entity @s armor.$(slot) #rvn:vessel run return run tellraw @s {"translate":"rvn.msg.no_piece","fallback":"Wear a metal piece in that slot.","color":"dark_gray"}
    $execute if items entity @s armor.$(slot) *[minecraft:custom_data~{rvn_infused:1b}] run return run tellraw @s {"translate":"rvn.msg.infused","fallback":"This piece already holds souls.","color":"dark_gray"}
    execute unless score @s rvn.bank matches 30.. run return run tellraw @s {"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"dark_gray"}
    scoreboard players remove @s rvn.bank 30
    $item modify entity @s armor.$(slot) rvn:infuse_$(slot)
    playsound minecraft:block.smithing_table.use player @s ~ ~ ~ 1 0.6
    particle minecraft:soul_fire_flame ~ ~1 ~ 0.4 0.6 0.4 0.02 25
    function rvn:altar/menu
""")
L("rvn.msg.no_piece", "Wear a metal piece in that slot.", "Porte une pièce en métal à cet emplacement.")
L("rvn.msg.infused", "This piece already holds souls.", "Cette pièce contient déjà des âmes.")

# Petit garde-fou : domain/build pose le tag rvn.building le temps de construire l'autel.
wfn("domain/build", """
    # rvn:domain/build {w} — construit l'ouvrage w au centre du domaine du joueur.
    # On se place au centre (x = id × 4096, y = 34, z = 0) ; l'ouvrage s'écrit en coordonnées relatives (~).
    tag @s add rvn.building
    execute store result storage rvn:tmp dom.x int 4096 run scoreboard players get @s rvn.id
    $data modify storage rvn:tmp dom.w set value "$(w)"
    function rvn:domain/build_m with storage rvn:tmp dom
    tag @s remove rvn.building
""")

# --- Jugement --------------------------------------------------------------------------
wfn("judgment/cast", """
    # rvn:judgment/cast — le rayon a tagué la cible (rvn.jtarget). On ouvre le duel.
    # La vraie recharge (150 s) est un score (rvn.jcd) : si l'on rate, on ne la paie pas.
    execute if score @s rvn.jcd matches 1.. run tag @e[tag=rvn.jtarget] remove rvn.jtarget
    execute if score @s rvn.jcd matches 1.. run return run title @s actionbar {"translate":"rvn.msg.judg_cd","fallback":"Judgment is not ready.","color":"dark_gray"}
    execute unless entity @e[tag=rvn.jtarget] run return run title @s actionbar {"translate":"rvn.msg.judg_miss","fallback":"No soul to judge in your sight.","color":"dark_gray"}
    execute if dimension rvn:ashen_reach run tag @e[tag=rvn.jtarget] remove rvn.jtarget
    execute if dimension rvn:ashen_reach run return run title @s actionbar {"translate":"rvn.msg.judg_here","fallback":"You already stand in your realm.","color":"dark_gray"}
    scoreboard players set @s rvn.jcd 3000
    scoreboard players set @s rvn.jt 200
    tag @s add rvn.judging
    # Points de retour : le lanceur sous p<id>, la cible sous j<id> (même dimension que le lanceur).
    execute store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
    function rvn:veil/save with storage rvn:tmp id
    function rvn:judgment/save_target with storage rvn:tmp id
    # La cible retient qui la juge et combien de temps.
    scoreboard players operation #id rvn.tmp = @s rvn.id
    execute as @e[tag=rvn.jtarget] run scoreboard players operation @s rvn.jsrc = #id rvn.tmp
    scoreboard players set @e[tag=rvn.jtarget] rvn.jt 200
    tag @e[tag=rvn.jtarget] add rvn.judged
    # Départ : la cible au sud du Cercle, le lanceur au nord, face à face.
    execute store result storage rvn:tmp dom.x int 4096 run scoreboard players get @s rvn.id
    function rvn:judgment/tp_both with storage rvn:tmp dom
    tag @e[tag=rvn.jtarget] remove rvn.jtarget
    title @s title {"translate":"rvn.msg.judg","fallback":"Judgment","color":"dark_red"}
    playsound minecraft:entity.wither.spawn player @a ~ ~ ~ 0.6 1.6
""")
wfn("judgment/save_target", """
    # rvn:judgment/save_target {id}
    $data modify storage rvn:ret j$(id).dim set from entity @s Dimension
    $execute as @e[tag=rvn.jtarget,limit=1] run data modify storage rvn:ret j$(id).x set from entity @s Pos[0]
    $execute as @e[tag=rvn.jtarget,limit=1] run data modify storage rvn:ret j$(id).y set from entity @s Pos[1]
    $execute as @e[tag=rvn.jtarget,limit=1] run data modify storage rvn:ret j$(id).z set from entity @s Pos[2]
""")
wfn("judgment/tp_both", """
    # rvn:judgment/tp_both {x} — arène : z = 20 (lanceur) et z = 28 (cible).
    $execute as @e[tag=rvn.jtarget,limit=1] in rvn:ashen_reach run tp @s $(x).5 35 28.5 0 0
    $execute in rvn:ashen_reach run tp @s $(x).5 35 20.5 0 0
""")
wfn("judgment/caster_tick", """
    # rvn:judgment/caster_tick — le lanceur compte les 10 s, puis rentre.
    scoreboard players remove @s rvn.jt 1
    execute if score @s rvn.jt matches 0 run function rvn:judgment/end
""")
wfn("judgment/end", """
    # rvn:judgment/end — fin du duel pour le lanceur : retour au point mémorisé.
    tag @s remove rvn.judging
    scoreboard players set @s rvn.jt 0
    execute if dimension rvn:ashen_reach run function rvn:veil/back
""")
wfn("judgment/judged_tick", """
    # rvn:judgment/judged_tick — en tant que chaque cible jugée (joueur ou créature).
    # Elle compte son propre temps : si le lanceur meurt ou se déconnecte, elle rentre quand même.
    scoreboard players remove @s rvn.jt 1
    execute if score @s rvn.jt matches ..0 run function rvn:judgment/release
""")
wfn("judgment/release", """
    # rvn:judgment/release — la cible rentre chez elle (clé j<id du lanceur>).
    tag @s remove rvn.judged
    execute store result storage rvn:tmp jid.id int 1 run scoreboard players get @s rvn.jsrc
    function rvn:judgment/release_m with storage rvn:tmp jid
""")
wfn("judgment/release_m", """
    # rvn:judgment/release_m {id}
    $execute unless data storage rvn:ret j$(id).dim run return 0
    $function rvn:veil/tp with storage rvn:ret j$(id)
""")
wfn("judgment/victory", """
    # rvn:judgment/victory — la cible est morte dans le royaume (pouvoir rvn:souls, entrée « verdict »).
    function rvn:souls/gain {n:10}
    effect give @s minecraft:strength 90 0
    effect give @s minecraft:resistance 90 0
    title @s subtitle {"translate":"rvn.msg.verdict","fallback":"The verdict is final.","color":"dark_red"}
    scoreboard players set @s rvn.jt 40
""")
L("rvn.msg.judg_cd", "Judgment is not ready.", "Le Jugement n'est pas prêt.")
L("rvn.msg.judg_miss", "No soul to judge in your sight.", "Aucune âme à juger devant toi.")
L("rvn.msg.judg_here", "You already stand in your realm.", "Tu es déjà dans ton royaume.")
L("rvn.msg.judg", "Judgment", "Jugement")
L("rvn.msg.verdict", "The verdict is final.", "Le verdict est sans appel.")

# --- HUD -----------------------------------------------------------------------------------
wfn("hud/sync", """
    # rvn:hud/sync — copie les scores dans les ressources Apoli (les jauges visibles).
    # Les scores restent la vérité ; les ressources ne servent qu'à l'affichage.
    scoreboard players operation #a rvn.tmp = @s rvn.anchor
    scoreboard players operation #a rvn.tmp /= #20 rvn.tmp
    apoli:resource operation @s rvn:anchor = #a rvn.tmp
    apoli:resource operation @s rvn:souls_bar = @s rvn.souls
    apoli:resource operation @s rvn:dark_tide_bar = @s rvn.tide
""")

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_v2.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_oath.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_extra.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_shroud.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_spirit.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_calling.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_bound.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_sight.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_realm.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_awaken.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_hud.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_ascend.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_polish.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_living.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_pact.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_name.py"), encoding="utf-8").read())

# ===========================================================================
# 5. Langues (resource pack)
# ===========================================================================

L("key.origins.ternary_active", "Active Power (Ternary)", "Pouvoir actif (tertiaire)")
wjson("pack.mcmeta", {"pack": {"pack_format": 34, "description": T(
    "rvn.pack.res", "§8§lREVENANT §7» §fResources\n§7Texts, shadows, icons",
    "§8§lREVENANT §7» §fRessources\n§7Textes, ombres, icônes")}}, root=RP)
for lang, d in LANG.items():
    wjson(f"assets/{NS}/lang/{lang}.json", dict(sorted(d.items())), root=RP)

print("datapack:", sum(len(f) for _, _, f in os.walk(DP)), "files · lang keys:", len(LANG["en_us"]))
