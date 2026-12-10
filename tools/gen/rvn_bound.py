# ===========================================================================
# 4 octies. La prison des mondes, le rivage des âmes, les parchemins de l'Appel
# (exécuté DANS rvn_build.py, après rvn_calling.py et avant rvn_hud.py)
# ===========================================================================
# 1. LA PRISON — un Revenant est LIÉ à un monde (rvn:ret a<id>.k : o = Overworld, n = Nether, e = End ;
#    Overworld au départ). Aucun portail ne le laisse passer : s'il en franchit un, il est rejeté à son
#    dernier sol sûr. La Brèche ne ramène QUE dans le monde auquel il est lié. Pour changer de monde,
#    il faut être APPELÉ : répondre à un appel le lie au monde de l'invocateur.
# 2. LE RIVAGE DES ÂMES — seule exception : depuis les Confins, il peut descendre seul dans le Nether,
#    et il arrive toujours dans une Vallée des âmes (le seul endroit où les deux mondes se touchent).
#    Il est alors lié au Nether. Là-bas : plus fort sur le sable et la terre des âmes, mais hors des
#    Vallées le Nether lui est hostile (Faiblesse, une âme portée rongée toutes les 10 s), et ses
#    ombres s'y défont (2 dégâts toutes les 10 s).
# 3. LES PETITS APPELS — lié au Nether, il entend de temps en temps (3 à 6 min) une sorcière ou un
#    piglin chaman qui l'appelle d'un faux nom. Répondre le jette dans l'Overworld, près de son dernier
#    sol sûr là-bas, face à l'invocateur. Sa vie lui est due pendant une minute (10 âmes).
# 4. LES PARCHEMINS — le rite est écrit sur cinq parchemins cachés dans les coffres des structures,
#    surtout dans le Nether (le berceau des nécromanciens). Le feu des âmes n'écoute que celui qui a
#    rassemblé les trois premiers (le Feu, le Nom, le Prix). Ajout par « global loot modifier » de
#    NeoForge (neoforge:add_table) : les tables vanilla ne sont pas réécrites.

KDIM = {"o": "minecraft:overworld", "n": "minecraft:the_nether", "e": "minecraft:the_end"}
KNAME = {"o": ("the Overworld", "l'Overworld"), "n": ("the Nether", "le Nether"), "e": ("the End", "l'End")}

# --------------------------------------------------------------------- 1. la prison
wfn("bound/id", """
    # rvn:bound/id — rvn:tmp an.id = mon numéro ; lien par défaut : l'Overworld.
    execute store result storage rvn:tmp an.id int 1 run scoreboard players get @s rvn.id
    function rvn:bound/default with storage rvn:tmp an
""")
wfn("bound/default", """
    $execute unless data storage rvn:ret a$(id).k run data modify storage rvn:ret a$(id).k set value "o"
""")
for k in KDIM:
    wfn(f"bound/set_{k}", f"""
    # rvn:bound/set_{k} — le Revenant est désormais lié à {KNAME[k][1]}.
    function rvn:bound/id
    data modify storage rvn:tmp an.k set value "{k}"
    function rvn:bound/set_m with storage rvn:tmp an
""")
wfn("bound/set_m", """
    $data modify storage rvn:ret a$(id).k set value "$(k)"
""")
wfn("bound/here", """
    # rvn:bound/here — lie le Revenant au monde où il se tient (après un appel).
    execute if dimension minecraft:overworld run function rvn:bound/set_o
    execute if dimension minecraft:the_nether run function rvn:bound/set_n
    execute if dimension minecraft:the_end run function rvn:bound/set_e
    tag @s add rvn.vtp
""")
wfn("bound/check", """
    # rvn:bound/check — chaque tick : a-t-il changé de monde SANS nous (donc par un portail) ?
    # rvn.dimc : 0 Overworld, 1 Nether, 2 End, 3 Confins, 4 un autre monde. Le tag rvn.vtp = « c'est nous ».
    scoreboard players set #d rvn.tmp 4
    execute if dimension minecraft:overworld run scoreboard players set #d rvn.tmp 0
    execute if dimension minecraft:the_nether run scoreboard players set #d rvn.tmp 1
    execute if dimension minecraft:the_end run scoreboard players set #d rvn.tmp 2
    execute if dimension rvn:ashen_reach run scoreboard players set #d rvn.tmp 3
    execute unless score @s rvn.dimc matches 0.. run scoreboard players operation @s rvn.dimc = #d rvn.tmp
    execute if entity @s[tag=rvn.vtp] run scoreboard players operation @s rvn.dimc = #d rvn.tmp
    tag @s remove rvn.vtp
    execute if score @s rvn.dimc = #d rvn.tmp run return 0
    execute if score @s rvn.dimc matches 3 run return run scoreboard players operation @s rvn.dimc = #d rvn.tmp
    execute if score #d rvn.tmp matches 3 run return run scoreboard players operation @s rvn.dimc = #d rvn.tmp
    function rvn:bound/reject
""")
wfn("bound/reject", """
    # rvn:bound/reject — un portail l'a emporté : le monde le recrache à son dernier sol sûr.
    execute store result storage rvn:tmp br.id int 1 run scoreboard players get @s rvn.id
    execute if score @s rvn.dimc matches 0 run data modify storage rvn:tmp br.k set value "o"
    execute if score @s rvn.dimc matches 1 run data modify storage rvn:tmp br.k set value "n"
    execute if score @s rvn.dimc matches 2 run data modify storage rvn:tmp br.k set value "e"
    execute if score @s rvn.dimc matches 4 run data modify storage rvn:tmp br.k set value "g"
    function rvn:breach/go with storage rvn:tmp br
    effect give @s minecraft:slowness 3 2 true
    effect give @s minecraft:darkness 2 0 true
    title @s actionbar {"translate":"rvn.msg.bound","fallback":"The portal will not take you. Only a call can carry you to another world.","color":"dark_aqua"}
    playsound minecraft:block.respawn_anchor.deplete player @s ~ ~ ~ 1 0.6
""")
L("rvn.msg.bound", "The portal will not take you. Only a call can carry you to another world.",
  "Le portail ne veut pas de toi. Seul un appel peut te porter dans un autre monde.")
wfn("breach/fallback_g", """
    function rvn:breach/fallback_o
""")

# La Brèche, refaite : [Revenir dans <mon monde>] et [Descendre au rivage des âmes]
for k, (en, fr) in KNAME.items():
    L(f"rvn.breach.ret_{k}", f"[Return to {en}]", f"[Revenir dans {fr}]")
L("rvn.breach.ret_h", "To your last safe ground in the world you are bound to.", "Vers ton dernier sol sûr, dans le monde auquel tu es lié.")
L("rvn.breach.shore", "[Descend to the Soul Shore]", "[Descendre au rivage des âmes]")
L("rvn.breach.shore_h", "Into a Soul Sand Valley of the Nether, where the two worlds touch. You will be bound to the Nether.",
  "Dans une Vallée des âmes du Nether, là où les deux mondes se touchent. Tu seras lié au Nether.")
L("rvn.breach.bound", "You are bound to %s. Only a call can carry you elsewhere.", "Tu es lié à %s. Seul un appel peut te porter ailleurs.")
for k, (en, fr) in KNAME.items():
    L(f"rvn.world.{k}", en, fr)
wfn("breach/menu", """
    # rvn:breach/menu — dans les Confins : Accroupi + Active 2, ou la ligne « Brèche » de l'Autel.
    execute if score @s rvn.reform matches 1.. run return run function rvn:breach/sealed
    function rvn:bound/id
    function rvn:breach/menu_m with storage rvn:tmp an
""")
wfn("breach/menu_m", """
    $data modify storage rvn:tmp an.k set from storage rvn:ret a$(id).k
    function rvn:breach/menu_k with storage rvn:tmp an
""")
wfn("breach/menu_k", """
    tellraw @s ["\\n",{"translate":"rvn.breach.title","fallback":"THE BREACH · where do you return?","color":"#6FECDE","bold":true}]
    $tellraw @s {"translate":"rvn.breach.bound","fallback":"You are bound to %s. Only a call can carry you elsewhere.","color":"gray","with":[{"translate":"rvn.world.$(k)","color":"white"}]}
    $tellraw @s [{"translate":"rvn.breach.ret_$(k)","color":"dark_aqua","clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 61"},"hoverEvent":{"action":"show_text","contents":{"translate":"rvn.breach.ret_h"}}},"   ",{"translate":"rvn.breach.shore","fallback":"[Descend to the Soul Shore]","color":"red","clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 63"},"hoverEvent":{"action":"show_text","contents":{"translate":"rvn.breach.shore_h"}}}]
    playsound minecraft:block.respawn_anchor.ambient player @s ~ ~ ~ 1 0.6
""")
wfn("breach/click", """
    # rvn:breach/click — 61 = revenir dans mon monde, 63 = descendre au rivage des âmes.
    execute if score @s rvn.reform matches 1.. run function rvn:breach/sealed
    execute if score @s rvn.reform matches 1.. run return run scoreboard players set @s rvn.menu 0
    execute if score @s rvn.menu matches 63 run function rvn:nether/descend
    execute if score @s rvn.menu matches 61 run function rvn:breach/home
    scoreboard players set @s rvn.menu 0
    tag @s remove rvn.at_altar
    tag @s add rvn.vtp
    effect give @s minecraft:darkness 2 0 true
    effect give @s minecraft:slow_falling 4 0 true
""")
wfn("breach/home", """
    function rvn:bound/id
    function rvn:breach/home_m with storage rvn:tmp an
""")
wfn("breach/home_m", """
    $data modify storage rvn:tmp br.k set from storage rvn:ret a$(id).k
    $data modify storage rvn:tmp br.id set value $(id)
    function rvn:breach/go with storage rvn:tmp br
    playsound minecraft:particle.soul_escape player @a ~ ~ ~ 1 0.5
""")

# --------------------------------------------------------------------- 2. le rivage des âmes
# Trouver une Vallée des âmes : « locate biome » ne donne qu'une DISTANCE. On la mesure depuis trois
# points (P, P + 64 x, P + 64 z) et on triangule : a = (d0² − d1² + 64²) / 128, b = (d0² − d2² + 64²) / 128.
wfn("nether/descend", """
    # rvn:nether/descend — depuis les Confins, vers la Vallée des âmes la plus proche de son dernier passage.
    # Deux passes : la première vise de loin, la seconde repart du point visé (de près, la mesure est fine).
    function rvn:bound/set_n
    execute store result storage rvn:tmp tri.id int 1 run scoreboard players get @s rvn.id
    data modify storage rvn:tmp tri.x set value 0
    data modify storage rvn:tmp tri.z set value 0
    function rvn:nether/start with storage rvn:tmp tri
    scoreboard players set #tri_ok rvn.tmp 1
    function rvn:nether/tri
    execute if score #tri_ok rvn.tmp matches 0 run return run function rvn:nether/lost
    data modify storage rvn:tmp tri.x set from storage rvn:tmp tri.tx
    data modify storage rvn:tmp tri.z set from storage rvn:tmp tri.tz
    function rvn:nether/tri
    execute if score #tri_ok rvn.tmp matches 0 run return run function rvn:nether/lost
    function rvn:nether/land with storage rvn:tmp tri
    execute at @s unless biome ~ ~ ~ minecraft:soul_sand_valley run function rvn:nether/land_near with storage rvn:tmp tri
    function rvn:nether/arrived
""")
wfn("nether/tri", """
    # rvn:nether/tri — depuis P = (tri.x, tri.z) : trois distances (P, P + 128 x, P + 128 z) → cible (tri.tx, tri.tz).
    # a = (d0² − d1² + 128²) / 256, b = (d0² − d2² + 128²) / 256.
    execute store result score #x0 rvn.tmp run data get storage rvn:tmp tri.x
    execute store result score #z0 rvn.tmp run data get storage rvn:tmp tri.z
    scoreboard players operation #x1 rvn.tmp = #x0 rvn.tmp
    scoreboard players add #x1 rvn.tmp 128
    scoreboard players operation #z2 rvn.tmp = #z0 rvn.tmp
    scoreboard players add #z2 rvn.tmp 128
    execute store result storage rvn:tmp tri.x1 int 1 run scoreboard players get #x1 rvn.tmp
    execute store result storage rvn:tmp tri.z2 int 1 run scoreboard players get #z2 rvn.tmp
    scoreboard players set #d0 rvn.tmp -1
    scoreboard players set #d1 rvn.tmp -1
    scoreboard players set #d2 rvn.tmp -1
    function rvn:nether/probe with storage rvn:tmp tri
    execute if score #d0 rvn.tmp matches ..-1 run return run scoreboard players set #tri_ok rvn.tmp 0
    execute if score #d1 rvn.tmp matches ..-1 run return run scoreboard players set #tri_ok rvn.tmp 0
    execute if score #d2 rvn.tmp matches ..-1 run return run scoreboard players set #tri_ok rvn.tmp 0
    scoreboard players operation #d0 rvn.tmp *= #d0 rvn.tmp
    scoreboard players operation #d1 rvn.tmp *= #d1 rvn.tmp
    scoreboard players operation #d2 rvn.tmp *= #d2 rvn.tmp
    scoreboard players set #k rvn.tmp 256
    scoreboard players operation #a rvn.tmp = #d0 rvn.tmp
    scoreboard players operation #a rvn.tmp -= #d1 rvn.tmp
    scoreboard players add #a rvn.tmp 16384
    scoreboard players operation #a rvn.tmp /= #k rvn.tmp
    scoreboard players operation #b rvn.tmp = #d0 rvn.tmp
    scoreboard players operation #b rvn.tmp -= #d2 rvn.tmp
    scoreboard players add #b rvn.tmp 16384
    scoreboard players operation #b rvn.tmp /= #k rvn.tmp
    scoreboard players operation #a rvn.tmp += #x0 rvn.tmp
    scoreboard players operation #b rvn.tmp += #z0 rvn.tmp
    execute store result storage rvn:tmp tri.tx int 1 run scoreboard players get #a rvn.tmp
    execute store result storage rvn:tmp tri.tz int 1 run scoreboard players get #b rvn.tmp
""")
wfn("nether/start", """
    # point de départ : son dernier sol sûr dans le Nether, sinon 0 0
    $execute if data storage rvn:ret n$(id).x store result storage rvn:tmp tri.x int 1 run data get storage rvn:ret n$(id).x
    $execute if data storage rvn:ret n$(id).z store result storage rvn:tmp tri.z int 1 run data get storage rvn:ret n$(id).z
""")
wfn("nether/probe", """
    $execute in minecraft:the_nether positioned $(x) 64 $(z) store result score #d0 rvn.tmp run locate biome minecraft:soul_sand_valley
    $execute in minecraft:the_nether positioned $(x1) 64 $(z) store result score #d1 rvn.tmp run locate biome minecraft:soul_sand_valley
    $execute in minecraft:the_nether positioned $(x) 64 $(z2) store result score #d2 rvn.tmp run locate biome minecraft:soul_sand_valley
""")
wfn("nether/land", """
    $execute in minecraft:the_nether run spreadplayers $(tx) $(tz) 0 8 under 100 false @s
""")
wfn("nether/land_near", """
    # à côté de la cible ? on élargit un peu
    $execute in minecraft:the_nether run spreadplayers $(tx) $(tz) 0 24 under 100 false @s
""")
wfn("nether/lost", """
    # aucune Vallée trouvée (monde sans Vallée des âmes) : un sol sûr du Nether
    function rvn:breach/fallback_n
    function rvn:nether/arrived
""")
wfn("nether/arrived", """
    tag @s add rvn.vtp
    title @s times 10 50 20
    title @s title {"translate":"rvn.msg.shore_t","fallback":"The Soul Shore","color":"dark_aqua"}
    title @s subtitle {"translate":"rvn.msg.shore_s","fallback":"Here the dead and the living share a border.","color":"gray"}
    playsound minecraft:ambient.soul_sand_valley.mood player @s ~ ~ ~ 1 0.8
""")
L("rvn.msg.shore_t", "The Soul Shore", "Le rivage des âmes")
L("rvn.msg.shore_s", "Here the dead and the living share a border.", "Ici, les morts et les vivants partagent une frontière.")
wfn("nether/tick", """
    # rvn:nether/tick — toutes les secondes, dans le Nether.
    execute if block ~ ~-0.3 ~ #minecraft:soul_speed_blocks run effect give @s minecraft:strength 3 0 true
    execute if block ~ ~-0.3 ~ #minecraft:soul_speed_blocks run effect give @s minecraft:resistance 3 0 true
    execute unless biome ~ ~ ~ minecraft:soul_sand_valley run effect give @s minecraft:weakness 3 0 true
""")
wfn("nether/slow_tick", """
    # rvn:nether/slow_tick — toutes les 10 s, dans le Nether : hors des Vallées, il se fait ronger ; ses ombres s'y défont.
    execute unless biome ~ ~ ~ minecraft:soul_sand_valley if score @s rvn.souls matches 1.. run scoreboard players remove @s rvn.souls 1
    scoreboard players operation #me rvn.tmp = @s rvn.id
    execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run damage @s 2 minecraft:magic
""")

# --------------------------------------------------------------------- 3. les petits appels (sorcière, piglin)
L("rvn.call.npc1", "A hedge witch mumbles a name that is not yours. Nothing will hold you.",
  "Une sorcière des haies marmonne un nom qui n'est pas le tien. Rien ne te retiendra.")
L("rvn.call.npc2", "A piglin shaman grunts a name that is not yours. Nothing will hold you.",
  "Un chaman piglin grogne un nom qui n'est pas le tien. Rien ne te retiendra.")
wfn("npc/ring", """
    # rvn:npc/ring — un petit appel : une sorcière (1) ou un piglin chaman (2), toujours d'un faux nom.
    execute store result score @s rvn.npck run random value 1..2
    scoreboard players set @s rvn.call 3
    scoreboard players set @s rvn.callt 1200
    playsound minecraft:block.bell.resonate player @s ~ ~ ~ 1 0.7
    tellraw @s ["\\n",{"translate":"rvn.call.head","fallback":"A CALL THROUGH THE VEIL","color":"#6FECDE","bold":true}]
    execute if score @s rvn.npck matches 1 run tellraw @s {"translate":"rvn.call.npc1","color":"gray"}
    execute if score @s rvn.npck matches 2 run tellraw @s {"translate":"rvn.call.npc2","color":"gray"}
    tellraw @s [{"translate":"rvn.call.answer","fallback":"[Answer]","color":"dark_aqua","bold":true,"clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 71"},"hoverEvent":{"action":"show_text","contents":{"translate":"rvn.call.npc_h","fallback":"Into the Overworld, near your last safe ground there. You will be bound to the Overworld."}}},"   ",{"translate":"rvn.call.refuse","fallback":"[Refuse]","color":"dark_gray","clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 72"}}]
""")
L("rvn.call.npc_h", "Into the Overworld, near your last safe ground there. You will be bound to the Overworld.",
  "Dans l'Overworld, près de ton dernier sol sûr là-bas. Tu seras lié à l'Overworld.")
wfn("npc/answer", """
    # rvn:npc/answer — répondre à un petit appel : l'Overworld, face à l'invocateur, dont la vie est due.
    scoreboard players set @s rvn.reform 0
    tag @s remove rvn.at_altar
    execute store result storage rvn:tmp br.id int 1 run scoreboard players get @s rvn.id
    data modify storage rvn:tmp br.k set value "o"
    function rvn:breach/go with storage rvn:tmp br
    function rvn:bound/set_o
    tag @s add rvn.vtp
    execute at @s if score @s rvn.npck matches 1 run summon minecraft:witch ^ ^ ^4 {Tags:["rvn.npc_owed"],Glowing:1b,PersistenceRequired:1b}
    execute at @s if score @s rvn.npck matches 2 run summon minecraft:piglin ^ ^ ^4 {Tags:["rvn.npc_owed"],Glowing:1b,PersistenceRequired:1b}
    execute at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.6 1 0.6 0.05 60
    execute at @s run playsound minecraft:entity.warden.emerge player @a ~ ~ ~ 1.5 0.8
    title @s actionbar {"translate":"rvn.call.npc_free","fallback":"Unbound. Their life is yours for one minute.","color":"dark_red"}
    scoreboard players set @s rvn.npcf 1200
    scoreboard players set @s rvn.call 0
    scoreboard players set @s rvn.callt 0
    advancement grant @s only rvn:revenant/called
""")
L("rvn.call.npc_free", "Unbound. Their life is yours for one minute.", "Libre. Sa vie t'appartient pendant une minute.")
wjson(f"data/{NS}/advancement/internal/npc_kill.json", {
    "criteria": {"k": {"trigger": "minecraft:player_killed_entity", "conditions": {
        "entity": [{"condition": "minecraft:entity_properties", "entity": "this",
                    "predicate": {"nbt": "{Tags:[\"rvn.npc_owed\"]}"}}]}}},
    "rewards": {"function": f"{NS}:npc/reap"}})
wfn("npc/reap", """
    # rvn:npc/reap — un petit invocateur a payé.
    advancement revoke @s only rvn:internal/npc_kill
    execute unless score @s rvn.npcf matches 1.. run return 0
    scoreboard players set @s rvn.npcf 0
    scoreboard players add @s rvn.souls 10
    function rvn:souls/clamp
    title @s actionbar {"translate":"rvn.call.npc_paid","fallback":"The false summoner has paid: 10 souls.","color":"dark_red"}
""")
L("rvn.call.npc_paid", "The false summoner has paid: 10 souls.", "L'invocateur parjure a payé : 10 âmes.")
wfn("npc/timer", """
    # rvn:npc/timer — lié au Nether, sans appel en cours et reformé : un petit appel toutes les 3 à 6 minutes.
    execute if score @s rvn.npct matches 1.. run return run scoreboard players remove @s rvn.npct 1
    execute store result score @s rvn.npct run random value 3600..7200
    execute if score @s rvn.call matches 1.. run return 0
    execute if score @s rvn.reform matches 1.. run return 0
    function rvn:npc/ring
""")
wfn("npc/if_nether", """
    $execute if data storage rvn:ret a$(id){k:"n"} run function rvn:npc/timer
""")

# --------------------------------------------------------------------- 4. les parchemins
SCROLLS = [
    (1, "I · Of the Blue Fire", "I · Du feu bleu",
     ["The dead do not hear a common flame.", "Kindle a campfire of souls, and keep it lit."],
     ["Les morts n'entendent pas une flamme ordinaire.", "Allume un feu de camp des âmes, et garde-le vivant."]),
    (2, "II · Of the Name", "II · Du nom",
     ["Write the name on paper, at the anvil.", "A whispered name is only half a name."],
     ["Écris le nom sur du papier, à l'enclume.", "Un nom murmuré n'est qu'une moitié de nom."]),
    (3, "III · Of the Price", "III · Du prix",
     ["Give the written name to the blue fire.", "The fire drinks from the one who calls."],
     ["Donne le nom écrit au feu bleu.", "Le feu boit à même celui qui appelle."]),
    (4, "IV · Of the True and the False", "IV · Du vrai et du faux",
     ["Speak it rightly, and it must keep its word.", "Speak it wrongly, and nothing binds it to you."],
     ["Dis-le juste, et il doit tenir parole.", "Dis-le faux, et plus rien ne le lie à toi."]),
    (5, "V · Of the Whisper", "V · Du murmure",
     ["It whispers its own name to the living,", "but only ever by halves. Listen."],
     ["Il souffle son propre nom aux vivants,", "mais toujours par moitié. Écoute."]),
]
# (parchemin, table vanilla, chance)
DROPS = [(1, "nether_bridge", 0.30), (1, "bastion_other", 0.20), (1, "ruined_portal", 0.12),
         (2, "bastion_treasure", 0.35), (2, "bastion_bridge", 0.20), (2, "stronghold_library", 0.30),
         (3, "nether_bridge", 0.25), (3, "bastion_hoglin_stable", 0.25), (3, "desert_pyramid", 0.10),
         (4, "end_city_treasure", 0.30), (4, "bastion_treasure", 0.15),
         (5, "ancient_city", 0.25), (5, "bastion_other", 0.15), (5, "woodland_mansion", 0.25)]


def scroll_components(n, en, fr, len_, lfr):
    L(f"rvn.scroll.{n}", en, fr)
    lore = []
    for i, (a, b) in enumerate(zip(len_, lfr)):
        L(f"rvn.scroll.{n}.{i}", a, b)
        lore.append(json.dumps({"translate": f"rvn.scroll.{n}.{i}", "fallback": a, "color": "gray", "italic": True}, ensure_ascii=False))
    lore.append(json.dumps({"translate": "rvn.scroll.foot", "fallback": "A Scroll of the Calling", "color": "dark_aqua", "italic": False}))
    return {"minecraft:custom_name": json.dumps({"translate": f"rvn.scroll.{n}", "fallback": en, "color": "#6FECDE", "italic": False}, ensure_ascii=False),
            "minecraft:lore": lore, "minecraft:custom_data": "{rvn_scroll:%d}" % n,
            "minecraft:rarity": "uncommon", "minecraft:enchantment_glint_override": True, "minecraft:max_stack_size": 1}


L("rvn.scroll.foot", "A Scroll of the Calling", "Un parchemin de l'Appel")
SCOMP = {n: scroll_components(n, en, fr, le, lf) for (n, en, fr, le, lf) in SCROLLS}
mods = []
for (n, table, ch) in DROPS:
    lt = f"scroll_{n}_{table}"
    wjson(f"data/{NS}/loot_table/scrolls/{lt}.json", {"type": "minecraft:chest", "pools": [{
        "rolls": 1, "conditions": [{"condition": "minecraft:random_chance", "chance": ch}],
        "entries": [{"type": "minecraft:item", "name": "minecraft:paper",
                     "functions": [{"function": "minecraft:set_components", "components": SCOMP[n]}]}]}]})
    wjson(f"data/{NS}/loot_modifiers/{lt}.json", {
        "type": "neoforge:add_table",
        "conditions": [{"condition": "neoforge:loot_table_id", "loot_table_id": f"minecraft:chests/{table}"}],
        "table": f"{NS}:scrolls/{lt}"})
    mods.append(f"{NS}:{lt}")
wjson("data/neoforge/loot_modifiers/global_loot_modifiers.json", {"replace": False, "entries": mods})

# des avancements (onglet à part, visible de tous) retiennent les parchemins trouvés
wjson(f"data/{NS}/advancement/calling/root.json", {
    "display": {"icon": {"id": "minecraft:paper"},
                "title": T("rvn.adv.calling.t", "The Calling", "L'Appel"),
                "description": dict(T("rvn.adv.calling.d", "Find the scrolls that teach how to call a Revenant.",
                                      "Retrouver les parchemins qui enseignent comment appeler un Revenant."), color="#E8E1CF"),
                "background": "minecraft:textures/block/soul_soil.png", "frame": "task",
                "show_toast": False, "announce_to_chat": False, "hidden": False},
    "criteria": {f"s{n}": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [
        {"items": "minecraft:paper", "predicates": {"minecraft:custom_data": "{rvn_scroll:%d}" % n}}]}} for n in SCOMP},
    "requirements": [[f"s{n}" for n in SCOMP]]})
for (n, en, fr, le, lf) in SCROLLS:
    wjson(f"data/{NS}/advancement/calling/s{n}.json", {
        "parent": f"{NS}:calling/root" if n == 1 else f"{NS}:calling/s{n - 1}",
        "display": {"icon": {"id": "minecraft:paper"}, "title": T(f"rvn.adv.scroll{n}.t", en, fr),
                    "description": dict(T(f"rvn.adv.scroll{n}.d", le[0] + " " + le[1], lf[0] + " " + lf[1]), color="#E8E1CF"),
                    "frame": "goal" if n == 5 else "task", "show_toast": True, "announce_to_chat": False, "hidden": False},
        "criteria": {"s": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [
            {"items": "minecraft:paper", "predicates": {"minecraft:custom_data": "{rvn_scroll:%d}" % n}}]}}}})

L("rvn.call.unread", "The blue fire does not know you. (Gather the first three Scrolls of the Calling.)",
  "Le feu bleu ne te connaît pas. (Rassemble les trois premiers parchemins de l'Appel.)")
def _give(n):
    c = SCOMP[n]
    q = lambda t: "'" + t.replace("\\", "\\\\").replace("'", "\\'") + "'"
    return ("give @s minecraft:paper[minecraft:custom_name=" + q(c["minecraft:custom_name"]) +
            ",minecraft:lore=[" + ",".join(q(x) for x in c["minecraft:lore"]) + "]" +
            ",minecraft:custom_data={rvn_scroll:%d},minecraft:rarity=uncommon,minecraft:enchantment_glint_override=true,minecraft:max_stack_size=1]" % n)


wfn("debug/scrolls", "\n".join(["    # rvn:debug/scrolls — les cinq parchemins."] + ["    " + _give(n) for n in SCOMP]))

# --------------------------------------------------------------------- branchements
hook("load", "\n".join(["scoreboard objectives add rvn.dimc dummy", "scoreboard objectives add rvn.npct dummy",
                        "scoreboard objectives add rvn.npck dummy", "scoreboard objectives add rvn.npcf dummy"]))
hook("tick/player", "\n".join([
    "execute store result score #nt rvn.tmp run time query gametime",
    "scoreboard players set #n20 rvn.tmp 20",
    "scoreboard players operation #nt rvn.tmp %= #n20 rvn.tmp",
    "execute if score #nt rvn.tmp matches 0 if dimension minecraft:the_nether run function rvn:nether/tick",
    "execute store result score #nt rvn.tmp run time query gametime",
    "scoreboard players set #n20 rvn.tmp 200",
    "scoreboard players operation #nt rvn.tmp %= #n20 rvn.tmp",
    "execute if score #nt rvn.tmp matches 0 if dimension minecraft:the_nether run function rvn:nether/slow_tick",
    "execute unless dimension minecraft:overworld unless dimension minecraft:the_end store result storage rvn:tmp nt.id int 1 run scoreboard players get @s rvn.id",
    "execute unless dimension minecraft:overworld unless dimension minecraft:the_end run function rvn:npc/if_nether with storage rvn:tmp nt",
    "execute if score @s rvn.npcf matches 1.. run scoreboard players remove @s rvn.npcf 1",
]))
hook("call/answer", "execute at @s run function rvn:bound/here")
hook("origin/added", "function rvn:bound/id")

