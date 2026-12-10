# ===========================================================================
# 4 decies. Les Confins ont un relief et des biomes (exécuté DANS rvn_build.py, après rvn_sight.py)
# ===========================================================================
# Le générateur « plat » est remplacé par un générateur de bruit très léger (pas de grottes, pas de
# minerais, pas d'eau, pas de structures, aucun « feature » : rapide sur les petites machines).
#  - le relief : un dégradé vertical (le sol tourne autour de y = 34) + deux bruits 2D (collines de
#    ~60 blocs et grandes ondulations de ~500 blocs) + un bruit 3D léger (surplombs) ;
#  - cinq biomes, choisis par deux bruits (température, humidité) :
#      Plaines de cendre (centre), Dunes d'os (froid, sec), Creux de sculk (froid, humide),
#      Aiguilles de basalte (chaud, sec), Marais des âmes (chaud, humide) ;
#  - autour de l'Autel de chaque domaine, la terre est aplanie (49 × 49) avant de bâtir.
# Note : dans un monde déjà commencé, les chunks déjà générés restent plats.

BIOMES = {
    "ashen_reach": dict(top="minecraft:soul_soil", under="minecraft:tuff", fog=5592668, part="minecraft:white_ash", p=0.035,
                        t=0.0, h=0.0, en="Ash Plains", fr="Plaines de cendre"),
    "bone_dunes": dict(top="minecraft:bone_block", under="minecraft:calcite", fog=8421752, part="minecraft:white_ash", p=0.05,
                       t=-0.6, h=-0.5, en="Bone Dunes", fr="Dunes d'os"),
    "sculk_hollows": dict(top="minecraft:sculk", under="minecraft:deepslate", fog=1716548, part="minecraft:sculk_soul", p=0.004,
                          t=-0.6, h=0.5, en="Sculk Hollows", fr="Creux de sculk"),
    "basalt_spires": dict(top="minecraft:basalt", under="minecraft:blackstone", fog=4210752, part="minecraft:ash", p=0.06,
                          t=0.6, h=-0.5, en="Basalt Spires", fr="Aiguilles de basalte"),
    "soul_marsh": dict(top="minecraft:soul_sand", under="minecraft:soul_soil", fog=2779987, part="minecraft:soul", p=0.003,
                       t=0.6, h=0.5, en="Soul Marsh", fr="Marais des âmes"),
}
for b, c in BIOMES.items():
    L(f"biome.{NS}.{b}", c["en"], c["fr"])
    wjson(f"data/{NS}/worldgen/biome/{b}.json", {
        "has_precipitation": False, "temperature": 0.5, "downfall": 0.0,
        "effects": {"fog_color": c["fog"], "sky_color": 3816000, "water_color": 4147797, "water_fog_color": 2237995,
                    "particle": {"options": {"type": c["part"]}, "probability": c["p"]},
                    "ambient_sound": "minecraft:ambient.soul_sand_valley.loop",
                    "mood_sound": {"sound": "minecraft:ambient.soul_sand_valley.mood", "tick_delay": 6000,
                                   "block_search_extent": 8, "offset": 2.0},
                    "additions_sound": {"sound": "minecraft:ambient.soul_sand_valley.additions", "tick_chance": 0.0111}},
        "spawners": {}, "spawn_costs": {}, "carvers": {}, "features": []})


def _n(noise, xz, y=0.0):
    return {"type": "minecraft:noise", "noise": noise, "xz_scale": xz, "y_scale": y}


def _mul(k, f):
    return {"type": "minecraft:mul", "argument1": k, "argument2": f}


def _add(a, b):
    return {"type": "minecraft:add", "argument1": a, "argument2": b}


final = _add({"type": "minecraft:y_clamped_gradient", "from_y": 0, "to_y": 80, "from_value": 1.2, "to_value": -1.6},
             _add(_mul(0.75, _n("minecraft:surface", 1.0)),
                  _add(_mul(0.6, _n("minecraft:erosion", 1.0)), _mul(0.22, _n("minecraft:surface_secondary", 1.0, 1.0)))))
router = {k: 0 for k in ("barrier", "fluid_level_floodedness", "fluid_level_spread", "lava", "continents", "erosion",
                         "depth", "ridges", "initial_density_without_jaggedness", "vein_toggle", "vein_ridged", "vein_gap")}
router.update({"temperature": _n("minecraft:temperature", 0.25), "vegetation": _n("minecraft:vegetation", 0.25),
               "final_density": final})


def _surf(b, c):
    st = lambda more: {"type": "minecraft:stone_depth", "offset": 0, "surface_type": "floor",
                       "add_surface_depth": more, "secondary_depth_range": 0}
    return {"type": "minecraft:condition", "if_true": {"type": "minecraft:biome", "biome_is": [f"{NS}:{b}"]},
            "then_run": {"type": "minecraft:sequence", "sequence": [
                {"type": "minecraft:condition", "if_true": st(False), "then_run": {"type": "minecraft:block", "result_state": {"Name": c["top"]}}},
                {"type": "minecraft:condition", "if_true": st(True), "then_run": {"type": "minecraft:block", "result_state": {"Name": c["under"]}}}]}}


wjson(f"data/{NS}/worldgen/noise_settings/ashen.json", {
    "sea_level": 0, "disable_mob_generation": True, "aquifers_enabled": False, "ore_veins_enabled": False,
    "legacy_random_source": False,
    "default_block": {"Name": "minecraft:deepslate", "Properties": {"axis": "y"}},
    "default_fluid": {"Name": "minecraft:air"},
    "noise": {"min_y": 0, "height": 256, "size_horizontal": 1, "size_vertical": 2},
    "noise_router": router, "spawn_target": [],
    "surface_rule": {"type": "minecraft:sequence", "sequence": [
        {"type": "minecraft:condition",
         "if_true": {"type": "minecraft:vertical_gradient", "random_name": "minecraft:bedrock_floor",
                     "true_at_and_below": {"above_bottom": 0}, "false_at_and_above": {"above_bottom": 4}},
         "then_run": {"type": "minecraft:block", "result_state": {"Name": "minecraft:bedrock"}}}] +
        [_surf(b, c) for b, c in BIOMES.items()]}})

wjson(f"data/{NS}/dimension/ashen_reach.json", {
    "type": f"{NS}:ashen",
    "generator": {"type": "minecraft:noise", "settings": f"{NS}:ashen",
                  "biome_source": {"type": "minecraft:multi_noise", "biomes": [
                      {"biome": f"{NS}:{b}", "parameters": {"temperature": c["t"], "humidity": c["h"], "continentalness": 0,
                                                             "erosion": 0, "weirdness": 0, "depth": 0, "offset": 0}}
                      for b, c in BIOMES.items()]}}})

# l'Autel se bâtit sur une clairière aplanie
_clear = ["    # rvn:domain/clear — aplanit 49 × 49 blocs autour du centre du domaine (sol à y 34, ciel libre jusqu'à y 100)."]
_clear.append("    fill ~-24 ~-13 ~-24 ~24 ~-1 ~24 minecraft:tuff")
_clear.append("    fill ~-24 ~ ~-24 ~24 ~ ~24 minecraft:soul_soil")
for y0 in range(1, 67, 12):
    _clear.append(f"    fill ~-24 ~{y0} ~-24 ~24 ~{min(y0 + 11, 66)} ~24 minecraft:air")
wfn("domain/clear", "\n".join(_clear))
wfn("domain/build_m", """
    # rvn:domain/build_m {x, w} — l'Autel (le premier ouvrage) aplanit d'abord sa clairière.
    $execute if data storage rvn:tmp dom{w:"altar"} in rvn:ashen_reach positioned $(x) 34 0 run function rvn:domain/clear
    $execute in rvn:ashen_reach positioned $(x) 34 0 run function rvn:domain/w/$(w)
""")
hook("veil/to_domain", "execute unless entity @s[tag=rvn.altar_built] run effect give @s minecraft:resistance 2 4 true")
