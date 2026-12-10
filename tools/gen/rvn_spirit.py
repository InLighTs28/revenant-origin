# ===========================================================================
# 4 sexies. L'esprit : on ne meurt pas, on est expulsé ; la Brèche ; la peau spectrale
# (exécuté DANS rvn_build.py, après rvn_shroud.py et avant rvn_hud.py)
# ===========================================================================
# 1. EXPULSION — le Revenant ne meurt jamais. Quand un coup devrait le tuer (apoli:prevent_death),
#    sa forme se défait et il est rejeté dans les Confins, devant son Autel. Il perd la moitié des
#    âmes portées (comme avant à la mort), garde son inventaire, et doit se REFORMER 30 s avant de
#    pouvoir rouvrir la Brèche. Sa Légion se dissipe avec lui.
# 2. LA BRÈCHE — dans les Confins, Accroupi + Active 2 (ou la ligne « Brèche » de l'Autel) ouvre un
#    choix : là où j'étais · l'Overworld · le Nether · l'End. Chaque destination ramène au dernier
#    endroit où tu as eu les pieds sur terre dans cette dimension (mémorisé toutes les 2 s).
#    Jamais visitée : Overworld = près du spawn du monde, Nether = un sol sûr près de 0 0,
#    End = la plate-forme d'obsidienne.
# 3. LA PEAU SPECTRALE — le corps du Revenant devient un esprit translucide, et une nuée d'étoiles
#    d'âme défile lentement à travers lui (deux calques apoli:custom_model_render, peints par
#    rvn_minionart.py). Un avatar Figura, s'il y en a un, passe par-dessus.

# --------------------------------------------------------------------- 1. expulsion
power("spirit", {
    "type": "apoli:multiple",
    "name": T("rvn.power.spirit.name", "§3Unbound Spirit", "§3Esprit sans attache"),
    "description": dict(T("rvn.power.spirit.desc",
        "You cannot die. You can only be undone, and the dark always gives you back.",
        "Tu ne peux pas mourir. On peut seulement te défaire, et le noir te rend toujours."), color=BONE),
    "badges": [badge("rvn.badge.spirit",
        "§3§lUNBOUND SPIRIT\n§fA killing blow §8→ §7you are expelled into the Ashen Reach\n§fYou lose §8→ §7half of your carried souls, your Legion\n§fYou keep §8→ §7your inventory\n§fReforming §8→ §730 s before the Breach opens again\n§fThe Breach §8→ §7sneak + secondary, in the Reach",
        "§3§lESPRIT SANS ATTACHE\n§fUn coup mortel §8→ §7tu es expulsé dans les Confins\n§fTu perds §8→ §7la moitié des âmes portées, ta Légion\n§fTu gardes §8→ §7ton inventaire\n§fReformation §8→ §730 s avant de rouvrir la Brèche\n§fLa Brèche §8→ §7accroupi + active 2, dans les Confins", "info")],
    "expel": {"type": "apoli:prevent_death", "entity_action": cmd(f"function {NS}:spirit/expel")},
    # la peau : un corps d'esprit translucide...
    "body": {"type": "apoli:custom_model_render", "mode": "texture",
             "wide_texture_location": f"{NS}:textures/entity/revenant/spirit_wide.png",
             "slim_texture_location": f"{NS}:textures/entity/revenant/spirit_slim.png",
             "render_type": "translucent", "render_as_overlay": False, "alpha": 0.85},
    # ... traversé d'étoiles d'âme qui défilent (calque lumineux)
    "stars": {"type": "apoli:custom_model_render", "mode": "texture",
              "wide_texture_location": f"{NS}:textures/entity/revenant/spirit_stars.png",
              "slim_texture_location": f"{NS}:textures/entity/revenant/spirit_stars.png",
              "render_type": "emissive", "render_as_overlay": True, "alpha": 0.9, "scroll_speed": 0.004},
})
POWERS_EXTRA = ["spirit"]

wfn("spirit/expel", """
    # rvn:spirit/expel — un coup mortel : on ne meurt pas, on est rejeté dans les Confins.
    function rvn:origin/respawned
    function rvn:legion/dismiss
    effect clear @s
    effect give @s minecraft:instant_health 1 1 true
    effect give @s minecraft:fire_resistance 10 0 true
    effect give @s minecraft:slow_falling 5 0 true
    # le point de retour « là où j'étais » = le dernier endroit sûr (pas l'endroit de la mort : lave, vide...)
    execute store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
    execute unless dimension rvn:ashen_reach run function rvn:spirit/keep_safe with storage rvn:tmp id
    function rvn:veil/to_domain
    scoreboard players set @s rvn.reform 600
    title @s times 10 60 20
    title @s title {"translate":"rvn.msg.expel_t","fallback":"Undone","color":"dark_aqua"}
    title @s subtitle {"translate":"rvn.msg.expel_s","fallback":"Your form unravels into the Ashen Reach.","color":"gray"}
    playsound minecraft:entity.allay.death player @s ~ ~ ~ 1 0.5
    particle minecraft:sculk_soul ~ ~1 ~ 0.4 0.8 0.4 0.05 40
    advancement grant @s only rvn:revenant/expelled
""")
L("rvn.msg.expel_t", "Undone", "Défait")
L("rvn.msg.expel_s", "Your form unravels into the Ashen Reach.", "Ta forme se défait dans les Confins.")
wfn("spirit/keep_safe", """
    # rvn:spirit/keep_safe {id} — le retour pointe sur le dernier sol sûr, s'il y en a un.
    $execute if data storage rvn:ret g$(id).dim run data modify storage rvn:ret p$(id) set from storage rvn:ret g$(id)
""")
hook("tick/player", "\n".join([
    "execute if score @s rvn.reform matches 1.. run scoreboard players remove @s rvn.reform 1",
    "execute if score @s rvn.reform matches 1 run title @s actionbar {\"translate\":\"rvn.msg.reformed\",\"fallback\":\"Your form holds again. The Breach will open.\",\"color\":\"dark_aqua\"}",
    # instantané du dernier sol sûr, toutes les 2 s, hors des Confins
    "function rvn:bound/check",
    "execute store result score #g rvn.tmp run time query gametime",
    "scoreboard players set #40 rvn.tmp 40",
    "scoreboard players operation #g rvn.tmp %= #40 rvn.tmp",
    "execute if score #g rvn.tmp matches 0 unless dimension rvn:ashen_reach unless block ~ ~ ~ #minecraft:portals if entity @s[nbt={OnGround:1b}] run function rvn:breach/snap_id",
    # marque neutre (échelle +0) que le client voit : l'avatar Figura ne s'allume que sur un Revenant
    "execute if score #g rvn.tmp matches 0 run attribute @s minecraft:generic.scale modifier add rvn:revenant 0 add_value",
]))
hook("origin/lost", "attribute @s minecraft:generic.scale modifier remove rvn:revenant")
L("rvn.msg.reformed", "Your form holds again. The Breach will open.", "Ta forme tient de nouveau. La Brèche s'ouvrira.")
hook("load", "scoreboard objectives add rvn.reform dummy")
wjson(f"data/{NS}/advancement/revenant/expelled.json", {
    "parent": f"{NS}:revenant/root",
    "display": {"icon": {"id": "minecraft:soul_lantern"},
                "title": T("rvn.adv.expelled.t", "Not Even Death", "Pas même la mort"),
                "description": dict(T("rvn.adv.expelled.d", "Be undone, and come back from the Ashen Reach.",
                                      "Être défait, et revenir des Confins."), color="#E8E1CF"),
                "frame": "task", "show_toast": True, "announce_to_chat": False, "hidden": False},
    "criteria": {"granted": {"trigger": "minecraft:impossible"}}})

# --------------------------------------------------------------------- 2. la Brèche
wfn("breach/snap_id", """
    execute store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
    function rvn:breach/snap with storage rvn:tmp id
""")
wfn("breach/snap", """
    # rvn:breach/snap {id} — retient le dernier sol sûr : g<id> (n'importe où), o/n/e<id> (par dimension).
    $data modify storage rvn:ret g$(id).dim set from entity @s Dimension
    $data modify storage rvn:ret g$(id).x set from entity @s Pos[0]
    $data modify storage rvn:ret g$(id).y set from entity @s Pos[1]
    $data modify storage rvn:ret g$(id).z set from entity @s Pos[2]
    $execute if dimension minecraft:overworld run data modify storage rvn:ret o$(id) set from storage rvn:ret g$(id)
    $execute if dimension minecraft:the_nether run data modify storage rvn:ret n$(id) set from storage rvn:ret g$(id)
    $execute if dimension minecraft:the_end run data modify storage rvn:ret e$(id) set from storage rvn:ret g$(id)
""")
BREACH = [(61, "p", "[Where I was]", "[Là où j'étais]", "dark_aqua", "The place you left, or your last safe ground.", "L'endroit que tu as quitté, ou ton dernier sol sûr."),
          (62, "o", "[Overworld]", "[Overworld]", "green", "Your last steps in the Overworld (or near the world spawn).", "Tes derniers pas dans l'Overworld (ou près du spawn)."),
          (63, "n", "[Nether]", "[Nether]", "red", "Your last steps in the Nether (or safe ground near 0 0).", "Tes derniers pas dans le Nether (ou un sol sûr près de 0 0)."),
          (64, "e", "[End]", "[End]", "light_purple", "Your last steps in the End (or the obsidian platform).", "Tes derniers pas dans l'End (ou la plate-forme d'obsidienne).")]
L("rvn.breach.title", "THE BREACH · where do you return?", "LA BRÈCHE · où reviens-tu ?")
parts = ['{"translate":"rvn.breach.title","fallback":"THE BREACH · where do you return?","color":"#6FECDE","bold":true}']
btns = []
for (v, k, en, fr, col, hen, hfr) in BREACH:
    L(f"rvn.breach.b{v}", en, fr)
    L(f"rvn.breach.h{v}", hen, hfr)
    btns.append(f'{{"translate":"rvn.breach.b{v}","fallback":"{en}","color":"{col}",'
                f'"clickEvent":{{"action":"run_command","value":"/trigger rvn.menu set {v}"}},'
                f'"hoverEvent":{{"action":"show_text","contents":{{"translate":"rvn.breach.h{v}","fallback":"{hen}"}}}}}}')
BREACH_LINE = "tellraw @s [" + ',"  ",'.join(btns) + "]"
wfn("breach/menu", f"""
    # rvn:breach/menu — dans les Confins : Accroupi + Active 2, ou la ligne « Brèche » de l'Autel.
    execute if score @s rvn.reform matches 1.. run return run function rvn:breach/sealed
    tellraw @s ["\\n",{parts[0]}]
    {BREACH_LINE}
    playsound minecraft:block.respawn_anchor.ambient player @s ~ ~ ~ 1 0.6
""")
wfn("breach/sealed", """
    # rvn:breach/sealed — encore en train de se reformer.
    scoreboard players operation #s rvn.tmp = @s rvn.reform
    scoreboard players add #s rvn.tmp 19
    scoreboard players set #20 rvn.tmp 20
    scoreboard players operation #s rvn.tmp /= #20 rvn.tmp
    title @s actionbar [{"translate":"rvn.msg.sealed","fallback":"Your form is still gathering. The Breach opens in %s s.","color":"dark_gray","with":[{"score":{"name":"#s","objective":"rvn.tmp"},"color":"aqua"}]}]
""")
L("rvn.msg.sealed", "Your form is still gathering. The Breach opens in %s s.", "Ta forme se rassemble encore. La Brèche s'ouvre dans %s s.")
wfn("breach/click", "\n".join([
    "    # rvn:breach/click — un bouton de la Brèche (rvn.menu = 61 à 64), seulement dans les Confins.",
    "    execute if score @s rvn.reform matches 1.. run function rvn:breach/sealed",
    "    execute if score @s rvn.reform matches 1.. run return run scoreboard players set @s rvn.menu 0",
    "    execute store result storage rvn:tmp br.id int 1 run scoreboard players get @s rvn.id",
] + [f'    execute if score @s rvn.menu matches {v} run data modify storage rvn:tmp br.k set value "{k}"' for (v, k, *_) in BREACH] + [
    "    function rvn:breach/go with storage rvn:tmp br",
    "    scoreboard players set @s rvn.menu 0",
    "    tag @s remove rvn.at_altar",
    "    effect give @s minecraft:darkness 2 0 true",
    "    effect give @s minecraft:slow_falling 4 0 true",
    "    playsound minecraft:particle.soul_escape player @a ~ ~ ~ 1 0.5",
]))
wfn("breach/go", """
    # rvn:breach/go {id, k} — vers le point mémorisé k<id> ; sinon, la sortie de secours de k.
    $execute if data storage rvn:ret $(k)$(id).dim run return run function rvn:veil/tp with storage rvn:ret $(k)$(id)
    $function rvn:breach/fallback_$(k)
""")
wfn("breach/fallback_p", """
    # jamais rien mémorisé : le dernier sol sûr, sinon l'Overworld
    execute store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
    function rvn:breach/fallback_p_m with storage rvn:tmp id
""")
wfn("breach/fallback_p_m", """
    $execute if data storage rvn:ret g$(id).dim run return run function rvn:veil/tp with storage rvn:ret g$(id)
    function rvn:breach/fallback_o
""")
wfn("breach/fallback_o", """
    # près du spawn du monde, sur un sol sûr
    execute in minecraft:overworld run spreadplayers 0 0 0 24 false @s
""")
wfn("breach/fallback_n", """
    # un sol sûr près de 0 0, sous le plafond du Nether
    execute in minecraft:the_nether run spreadplayers 0 0 0 24 under 110 false @s
""")
wfn("breach/fallback_e", """
    # la plate-forme d'obsidienne de l'End (on la reforme si besoin)
    execute in minecraft:the_end run fill 98 48 -2 102 48 2 minecraft:obsidian
    execute in minecraft:the_end run fill 98 49 -2 102 51 2 minecraft:air
    execute in minecraft:the_end run tp @s 100.5 49 0.5 90 0
""")

# --------------------------------------------------------------------- 4. l'état visible (pour l'avatar compagnon)
# Des marques neutres (échelle +0) que le client voit : rvn:st_<état>. Posées et retirées seulement
# quand l'état change (tags rvn.f_<état>), pour ne rien renvoyer au client le reste du temps.
FIG = [("fade1", "score @s rvn.anchor matches ..999"), ("fade2", "score @s rvn.anchor matches ..399"),
       ("undone", "score @s rvn.undone matches 1.."), ("reform", "score @s rvn.reform matches 1.."),
       ("call", "score @s rvn.call matches 1.."), ("sun", "entity @s[tag=rvn.sun]"), ("meld", "entity @s[tag=rvn.melded]")]
lines = ["    # rvn:fig/state — toutes les 10 ticks : les marques d'état suivent l'état réel."]
for k, cond in FIG:
    lines.append(f"    execute if {cond} unless entity @s[tag=rvn.f_{k}] run function rvn:fig/on_{k}")
    lines.append(f"    execute unless {cond} if entity @s[tag=rvn.f_{k}] run function rvn:fig/off_{k}")
    wfn(f"fig/on_{k}", f"""
    tag @s add rvn.f_{k}
    attribute @s minecraft:generic.scale modifier add rvn:st_{k} 0 add_value
""")
    wfn(f"fig/off_{k}", f"""
    tag @s remove rvn.f_{k}
    attribute @s minecraft:generic.scale modifier remove rvn:st_{k}
""")
wfn("fig/state", "\n".join(lines))
hook("load", "scoreboard objectives add rvn.undone dummy")
hook("spirit/expel", "scoreboard players set @s rvn.undone 40")
hook("tick/player", "\n".join([
    "execute if score @s rvn.undone matches 1.. run scoreboard players remove @s rvn.undone 1",
    "execute store result score #fg rvn.tmp run time query gametime",
    "scoreboard players set #f10 rvn.tmp 10",
    "scoreboard players operation #fg rvn.tmp %= #f10 rvn.tmp",
    "execute if score #fg rvn.tmp matches 0 run function rvn:fig/state",
]))
hook("origin/lost", "\n".join([f"function rvn:fig/off_{k}" for k, _ in FIG]))
