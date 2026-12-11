# ===========================================================================
# 4 duodecies. Des Confins vivants : ruines, ossuaires, âmes errantes
# (exécuté DANS rvn_build.py, tout à la fin, après rvn_polish.py)
# ===========================================================================
# - Décor généré : colonnes de pierre brisées, piliers d'os, fossiles (ceux du jeu) dans le sol.
# - Âmes errantes : de petites lueurs dérivent autour du Revenant dans les Confins. S'en approcher
#   les recueille (+2 âmes). Au plus 3 à la fois autour de lui, elles s'éteignent seules au bout de 2 min.

# --------------------------------------------------------------------- décor
def cfeat(name, obj):
    wjson(f"data/{NS}/worldgen/configured_feature/{name}.json", obj)


def pfeat(name, feat, chance):
    wjson(f"data/{NS}/worldgen/placed_feature/{name}.json", {
        "feature": f"{NS}:{feat}",
        "placement": [{"type": "minecraft:rarity_filter", "chance": chance},
                      {"type": "minecraft:in_square"},
                      {"type": "minecraft:heightmap", "heightmap": "WORLD_SURFACE_WG"},
                      {"type": "minecraft:biome"}]})


def column(name, layers):
    cfeat(name, {"type": "minecraft:block_column", "config": {
        "direction": "up", "prioritize_tip": True,
        "allowed_placement": {"type": "minecraft:matching_blocks", "blocks": "minecraft:air"},
        "layers": [{"height": h, "provider": {"type": "minecraft:simple_state_provider", "state": {"Name": b}}}
                   for (h, b) in layers]}})


column("ruin_column", [({"type": "minecraft:uniform", "min_inclusive": 2, "max_inclusive": 5}, "minecraft:cracked_deepslate_bricks"),
                       (1, "minecraft:chiseled_deepslate")])
column("ruin_stump", [({"type": "minecraft:uniform", "min_inclusive": 1, "max_inclusive": 2}, "minecraft:cracked_deepslate_bricks"),
                      (1, "minecraft:deepslate_brick_slab")])
column("bone_pillar", [({"type": "minecraft:uniform", "min_inclusive": 2, "max_inclusive": 6}, "minecraft:bone_block")])
column("soul_lamp", [(1, "minecraft:polished_blackstone_wall"), (1, "minecraft:soul_lantern")])
pfeat("ruin_column", "ruin_column", 9)
pfeat("ruin_stump", "ruin_stump", 6)
pfeat("bone_pillar", "bone_pillar", 7)
pfeat("soul_lamp", "soul_lamp", 28)
DECOR = {"ashen_reach": ["ruin_column", "ruin_stump", "soul_lamp"],
         "bone_dunes": ["bone_pillar", "bone_pillar", "ruin_stump"],
         "sculk_hollows": ["ruin_stump", "soul_lamp"],
         "basalt_spires": ["ruin_column"],
         "soul_marsh": ["bone_pillar", "soul_lamp"]}
for b, feats in DECOR.items():
    p = os.path.join(DP, "data", NS, "worldgen", "biome", b + ".json")
    d = json.load(open(p, encoding="utf-8"))
    steps = [[] for _ in range(11)]
    steps[3] = ["minecraft:fossil_upper"] if b in ("bone_dunes", "ashen_reach", "soul_marsh") else []
    steps[4] = sorted({f"{NS}:{f}" for f in feats})
    d["features"] = steps
    wjson(f"data/{NS}/worldgen/biome/{b}.json", d)

# --------------------------------------------------------------------- âmes errantes
wfn("reach/wisps", """
    # rvn:reach/wisps — chaque seconde, Revenant dans les Confins : vieillir, dériver, apparaître.
    execute as @e[type=minecraft:marker,tag=rvn.wisp,distance=..64] at @s run function rvn:reach/wisp_age
    execute store result score #w rvn.tmp if entity @e[type=minecraft:marker,tag=rvn.wisp,distance=..40]
    execute if score #w rvn.tmp matches 3.. run return 0
    execute store result score #r rvn.tmp run random value 0..3
    execute unless score #r rvn.tmp matches 0 run return 0
    summon minecraft:marker ~ ~ ~ {Tags:["rvn.wisp","rvn.wisp_new"]}
    execute as @e[type=minecraft:marker,tag=rvn.wisp_new] run spreadplayers ~ ~ 4 22 false @s
    execute as @e[type=minecraft:marker,tag=rvn.wisp_new] at @s run tp @s ~ ~1.3 ~
    tag @e[type=minecraft:marker,tag=rvn.wisp_new] remove rvn.wisp_new
""")
wfn("reach/wisp_age", """
    scoreboard players add @s rvn.wt 1
    execute if score @s rvn.wt matches 120.. run return run kill @s
    execute store result entity @s Rotation[0] float 1 run random value 0..359
    execute rotated as @s if block ^ ^ ^0.7 #rvn:passable run tp @s ^ ^ ^0.7
""")
wfn("reach/wisp_near", """
    # rvn:reach/wisp_near — chaque tick : les lueurs proches, et la cueillette.
    execute as @e[type=minecraft:marker,tag=rvn.wisp,distance=..32] at @s run particle minecraft:soul ~ ~ ~ 0.12 0.18 0.12 0.005 1
    execute as @e[type=minecraft:marker,tag=rvn.wisp,distance=..32] at @s run particle minecraft:soul_fire_flame ~ ~ ~ 0.05 0.05 0.05 0 1
    execute if entity @e[type=minecraft:marker,tag=rvn.wisp,distance=..1.8] run function rvn:reach/wisp_take
""")
wfn("reach/wisp_take", """
    kill @e[type=minecraft:marker,tag=rvn.wisp,distance=..1.8,limit=1,sort=nearest]
    function rvn:souls/gain {n:2}
    playsound minecraft:entity.allay.item_taken player @s ~ ~ ~ 0.8 0.6
    particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.5 0.3 0.03 8
""")
hook("load", "scoreboard objectives add rvn.wt dummy")
hook("tick/player", "\n".join([
    "execute if dimension rvn:ashen_reach if score @s rvn.cinek matches 0 run function rvn:reach/wisp_near",
    "execute if score #h rvn.tmp matches 0 if dimension rvn:ashen_reach if score @s rvn.cinek matches 0 run function rvn:reach/wisps",
]))
L("rvn.hint.wisp", "Lost souls drift through the Reach. They come to you if you let them.",
  "Des âmes perdues dérivent dans les Confins. Elles viennent à toi si tu les laisses faire.")
hook("hint/tick", "\n".join([
    'execute if entity @e[type=minecraft:marker,tag=rvn.wisp,distance=..10] unless entity @s[tag=rvn.h_wisp] run tellraw @s ["",{"text":"  ✦ ","color":"#2E8A8A"},{"translate":"rvn.hint.wisp","fallback":"Lost souls drift through the Reach. They come to you if you let them.","color":"#8FB8B4","italic":true}]',
    "execute if entity @e[type=minecraft:marker,tag=rvn.wisp,distance=..10] run tag @s add rvn.h_wisp",
]))
