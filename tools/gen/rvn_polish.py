# ===========================================================================
# 5. Finitions (exécuté EN DERNIER dans rvn_build.py, après rvn_ascend.py)
# ===========================================================================
# 1. Les Confins défont les vivants : toute créature qui n'est pas un mort-vivant s'y désagrège.
# 2. La Vue des âmes ne clignote plus : le serveur décide « noir / clair » avec une marge (on l'allume
#    dès qu'il fait noir, on ne l'éteint qu'après 3 s de vraie lumière), et le client suit une ressource.
# 3. Le parvis : l'Autel devient une place ronde, des allées, des lanternes, et une flèche de pierre noire
#    coiffée d'un feu de signal ; une colonne d'âmes monte au-dessus, visible de loin ; la Boussole de
#    l'Autel (bouton du menu) pointe vers lui depuis n'importe où dans les Confins.
# 4. Les menus du chat sont mis en page (sections, retraits), et chaque texte traduit a un texte de
#    secours : sans le pack de ressources, on lit de l'anglais, jamais une clé brute.
# 5. La Possession dépend de la cible : chances et durée baissent avec ses PV max et son armure.

# --------------------------------------------------------------------- 1. les vivants se défont
wfn("reach/unmake", """
    # rvn:reach/unmake — toutes les secondes, dans les Confins : les vivants (pas les morts-vivants) se défont.
    execute as @e[distance=..96,type=!minecraft:player,type=!#minecraft:undead,tag=!rvn.shadow] if data entity @s Health at @s run function rvn:reach/unmake_one
""")
wfn("reach/unmake_one", """
    damage @s 3 minecraft:magic
    particle minecraft:sculk_soul ~ ~0.6 ~ 0.3 0.4 0.3 0.02 4
    particle minecraft:white_ash ~ ~0.8 ~ 0.3 0.5 0.3 0 10
""")
hook("tick/player", "\n".join([
    "execute store result score #u rvn.tmp run time query gametime",
    "scoreboard players set #u20 rvn.tmp 20",
    "scoreboard players operation #u rvn.tmp %= #u20 rvn.tmp",
    "execute if score #u rvn.tmp matches 0 if dimension rvn:ashen_reach run function rvn:reach/unmake",
]))

# --------------------------------------------------------------------- 2. la vue, sans clignoter
wjson(f"data/{NS}/predicate/dark.json", {"condition": "minecraft:location_check", "predicate": {"light": {"light": {"max": 5}}}})
wjson(f"data/{NS}/predicate/bright.json", {"condition": "minecraft:location_check", "predicate": {"light": {"light": {"min": 10}}}})
wfn("sight/tick", """
    # rvn:sight/tick — toutes les 5 ticks. rvn.sight : 12 = allumée pour 3 s ; la lumière la fait redescendre.
    execute if predicate rvn:dark run scoreboard players set @s rvn.sight 12
    execute if dimension rvn:ashen_reach run scoreboard players set @s rvn.sight 12
    execute if predicate rvn:bright if score @s rvn.sight matches 1.. run scoreboard players remove @s rvn.sight 1
    scoreboard players set #s rvn.tmp 0
    execute if score @s rvn.sight matches 1.. run scoreboard players set #s rvn.tmp 1
    apoli:resource operation @s rvn:sight_on = #s rvn.tmp
""")
hook("load", "scoreboard objectives add rvn.sight dummy")
hook("tick/player", "\n".join([
    "execute store result score #v rvn.tmp run time query gametime",
    "scoreboard players set #v5 rvn.tmp 5",
    "scoreboard players operation #v rvn.tmp %= #v5 rvn.tmp",
    "execute if score #v rvn.tmp matches 0 run function rvn:sight/tick",
]))

# --------------------------------------------------------------------- 3. le parvis de l'Autel
def _disc(r, block, y=0, hollow=0):
    out = []
    for dz in range(-r, r + 1):
        w = int((r * r - dz * dz) ** 0.5 + 0.35)
        if hollow:
            wi = int(max(0, hollow * hollow - dz * dz) ** 0.5 + 0.35) if abs(dz) < hollow else -1
            if wi >= 0:
                out.append(f"fill ~-{w} ~{y} ~{dz} ~-{wi + 1} ~{y} ~{dz} {block}")
                out.append(f"fill ~{wi + 1} ~{y} ~{dz} ~{w} ~{y} ~{dz} {block}")
                continue
        out.append(f"fill ~-{w} ~{y} ~{dz} ~{w} ~{y} ~{dz} {block}")
    return out


lobby = ["# Ouvrage : le parvis de l'Autel. Une place ronde, quatre allées, huit lanternes, une flèche au nord."]
lobby += _disc(12, "minecraft:polished_blackstone_bricks")
lobby += _disc(12, "minecraft:chiseled_polished_blackstone", hollow=11)
lobby += _disc(6, "minecraft:polished_deepslate")
lobby += _disc(3, "minecraft:deepslate_tiles")
for (ax, az) in ((0, 1), (0, -1), (1, 0), (-1, 0)):
    a, b = 13, 24
    if ax:
        lobby.append(f"fill ~{a * ax} ~ ~-1 ~{b * ax} ~ ~1 minecraft:polished_blackstone")
        lobby.append(f"fill ~{b * ax} ~1 ~-2 ~{b * ax} ~1 ~-2 minecraft:soul_lantern")
    else:
        lobby.append(f"fill ~-1 ~ ~{a * az} ~1 ~ ~{b * az} minecraft:polished_blackstone")
for i in range(8):
    import math as _m
    x = round(9 * _m.cos(i * _m.pi / 4 + _m.pi / 8))
    z = round(9 * _m.sin(i * _m.pi / 4 + _m.pi / 8))
    lobby.append(f"fill ~{x} ~1 ~{z} ~{x} ~2 ~{z} minecraft:polished_blackstone_wall")
    lobby.append(f"setblock ~{x} ~3 ~{z} minecraft:soul_lantern")
lobby += ["setblock ~ ~1 ~ minecraft:reinforced_deepslate",
          "fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:chiseled_deepslate",
          # la flèche
          "fill ~-2 ~1 ~-17 ~2 ~3 ~-13 minecraft:polished_blackstone_bricks",
          "fill ~-1 ~4 ~-16 ~1 ~12 ~-14 minecraft:polished_blackstone",
          "fill ~ ~13 ~-15 ~ ~24 ~-15 minecraft:chiseled_polished_blackstone",
          "setblock ~ ~25 ~-15 minecraft:soul_campfire[signal_fire=true,lit=true]",
          "setblock ~ ~24 ~-15 minecraft:hay_block",
          "setblock ~ ~23 ~-15 minecraft:chiseled_polished_blackstone",
          "setblock ~-1 ~13 ~-15 minecraft:soul_lantern[hanging=false]",
          "setblock ~1 ~13 ~-15 minecraft:soul_lantern[hanging=false]",
          "setblock ~ ~13 ~-14 minecraft:soul_lantern[hanging=false]",
          "setblock ~ ~13 ~-16 minecraft:soul_lantern[hanging=false]",
          "tag @a[tag=rvn.building] add rvn.altar_built",
          "particle minecraft:sculk_soul ~ ~2 ~ 3 1 3 0.02 120 force"]
wfn("domain/w/altar", "\n".join(lobby))

wfn("reach/beacon", """
    # rvn:reach/beacon — toutes les secondes : une colonne d'âmes monte au-dessus de mon Autel (visible de loin).
    execute store result storage rvn:tmp bc.x int 4096 run scoreboard players get @s rvn.id
    function rvn:reach/beacon_m with storage rvn:tmp bc
""")
wfn("reach/beacon_m", """
    $execute in rvn:ashen_reach positioned $(x) 62 -15 run particle minecraft:soul_fire_flame ~0.5 ~20 ~0.5 0.15 20 0.15 0 30 force @a[distance=..400]
    $execute in rvn:ashen_reach positioned $(x) 62 -15 run particle minecraft:end_rod ~0.5 ~25 ~0.5 0.1 25 0.1 0 8 force @a[distance=..400]
""")
hook("tick/player", "execute if score #u rvn.tmp matches 0 if dimension rvn:ashen_reach run function rvn:reach/beacon")

L("rvn.item.compass", "Compass of the Altar", "Boussole de l'Autel")
wfn("altar/compass", """
    # rvn:altar/compass — une boussole qui pointe vers mon Autel, dans les Confins.
    execute store result storage rvn:tmp bc.x int 4096 run scoreboard players get @s rvn.id
    function rvn:altar/compass_m with storage rvn:tmp bc
""")
wfn("altar/compass_m", """
    $give @s minecraft:compass[minecraft:lodestone_tracker={target:{dimension:"rvn:ashen_reach",pos:[I;$(x),35,0]},tracked:false},minecraft:custom_name='{"translate":"rvn.item.compass","fallback":"Compass of the Altar","color":"#6FECDE","italic":false}']
""")
wfn("debug/lobby", """
    # rvn:debug/lobby — reconstruit la clairière et le parvis de MON domaine (mondes déjà commencés).
    tag @s add rvn.building
    execute store result storage rvn:tmp dom.x int 4096 run scoreboard players get @s rvn.id
    data modify storage rvn:tmp dom.w set value "altar"
    function rvn:domain/build_m with storage rvn:tmp dom
    tag @s remove rvn.building
""")

# --------------------------------------------------------------------- 4. menus mis en page
SEC = {"souls": ("Souls", "Âmes"), "realm": ("The realm", "Le domaine"), "forge": ("The Vessel", "L'Enveloppe"),
       "legion": ("The Legion", "La Légion"), "oath": ("The Oath", "Le Serment"), "voice": ("The voice", "La voix"),
       "asc": ("Ascension", "Ascension"), "breach": ("The Breach", "La Brèche")}
for k, (en, fr) in SEC.items():
    L(f"rvn.sec.{k}", en, fr)


def _sec(k):
    en = SEC[k][0]
    return ('tellraw @s [{"text":" ◆ ","color":"#2E8A8A"},{"translate":"rvn.sec.%s","fallback":"%s","color":"#9FE8DE","bold":true}]' % (k, en))


L("rvn.menu.compass", "[Compass of the Altar]", "[Boussole de l'Autel]")
L("rvn.menu.compass_h", "A compass that always points to your Altar in the Ashen Reach.",
  "Une boussole qui pointe toujours vers ton Autel, dans les Confins.")
_mp = os.path.join(DP, "data", NS, "function", "altar", "menu.mcfunction")
_old = open(_mp, encoding="utf-8").read().split("\n")
_new, _seen = [], set()
BAR = '{"text":"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━","color":"#1F4A50","strikethrough":false}'
for line in _old:
    if not line.strip():
        continue
    if line.startswith("#"):
        _new.append(line)
        continue
    if '"rvn.menu.title"' in line:
        _new.append('tellraw @s ["\\n",' + BAR + ']')
        _new.append('tellraw @s [{"text":"  ☠  ","color":"#6FECDE"},{"translate":"rvn.menu.title","fallback":"ALTAR OF THE ASHEN REACH","color":"#E8E1CF","bold":true}]')
        _new.append('tellraw @s [' + BAR + ']')
        continue
    for key, sec in (('"rvn.menu.state"', "souls"), ('"rvn.menu.build"', "realm"), ('"rvn.menu.forge"', "forge"),
                     ('"rvn.menu.ossuary"', "legion"), ('"rvn.menu.threshold"', "oath"), ('"rvn.menu.renounce"', "oath"),
                     ('"rvn.menu.whisper"', "voice"), ('function rvn:ascend/cost', "asc"), ('function rvn:breach/menu', "breach")):
        if key in line and sec not in _seen:
            _seen.add(sec)
            if sec != "breach":
                _new.append(("execute if score @s rvn.emp matches 5.. run " if sec == "asc" else
                             "execute if entity @s[tag=rvn.p_forge] run " if sec == "forge" else "") + _sec(sec))
    line = line.replace('run tellraw @s [{', 'run tellraw @s ["   ",{').replace('run tellraw @s ["  ",', 'run tellraw @s ["   ",')
    if line.startswith('tellraw @s [{'):
        line = 'tellraw @s ["   ",{' + line[len('tellraw @s [{'):]
    elif line.startswith('tellraw @s ["  ",'):
        line = 'tellraw @s ["   ",' + line[len('tellraw @s ["  ",'):]
    elif line.startswith('tellraw @s {'):
        line = 'tellraw @s ["   ",{' + line[len('tellraw @s {'):] + ']'
    elif ' run tellraw @s {' in line:
        a, b = line.split(' run tellraw @s {', 1)
        line = a + ' run tellraw @s ["   ",{' + b + ']'
    if '"rvn.menu.ossuary"' in line:
        line = line[:-1] + ',"  ",{"translate":"rvn.menu.compass","fallback":"[Compass of the Altar]","color":"#6FECDE","clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 74"},"hoverEvent":{"action":"show_text","contents":{"translate":"rvn.menu.compass_h","fallback":"A compass that always points to your Altar in the Ashen Reach."}}}]'
    _new.append(line)
_new.append('tellraw @s [' + BAR + ']')
open(_mp, "w", encoding="utf-8", newline="\n").write("\n".join(_new) + "\n")
hook("altar/do", "execute if score @s rvn.menu matches 74 run function rvn:altar/compass")

# la Brèche : mêmes codes visuels, et des textes de secours pour chaque monde
wfn("breach/menu_k", "\n".join([
    "    # rvn:breach/menu_k {k} — la section « Brèche » (dans l'Autel, ou seule avec Accroupi + Active 2).",
    "    $data modify storage rvn:tmp an.k2 set value \"$(k)\"",
    "    " + _sec("breach"),
] + [
    f'    execute if data storage rvn:tmp an{{k:"{k}"}} run tellraw @s ["   ",{{"translate":"rvn.breach.bound","fallback":"You are bound to %s. Only a call can carry you elsewhere.","color":"gray","italic":true,"with":[{{"translate":"rvn.world.{k}","fallback":"{en}","color":"white","italic":false}}]}}]'
    for k, (en, fr) in KNAME.items()
] + [
    f'    execute if data storage rvn:tmp an{{k:"{k}"}} run tellraw @s ["   ",{{"translate":"rvn.breach.ret_{k}","fallback":"[Return to {en}]","color":"#6FECDE","clickEvent":{{"action":"run_command","value":"/trigger rvn.menu set 61"}},"hoverEvent":{{"action":"show_text","contents":{{"translate":"rvn.breach.ret_h","fallback":"To your last safe ground in the world you are bound to."}}}}}},"   ",{{"translate":"rvn.breach.shore","fallback":"[Descend to the Soul Shore]","color":"#E0705A","clickEvent":{{"action":"run_command","value":"/trigger rvn.menu set 63"}},"hoverEvent":{{"action":"show_text","contents":{{"translate":"rvn.breach.shore_h","fallback":"Into a Soul Sand Valley of the Nether, where the two worlds touch. You will be bound to the Nether."}}}}}}]'
    for k, (en, fr) in KNAME.items()
] + ["    playsound minecraft:block.respawn_anchor.ambient player @s ~ ~ ~ 1 0.6"]))

# --------------------------------------------------------------------- 5. la Possession selon la cible
wfn("usurp/roll", """
    # rvn:usurp/roll — en tant que la CIBLE. Chances (%) = 100 − 1,2 × PV max − 3 × armure (entre 15 et 95).
    # Durée (ticks) = 600 − 4 × PV max − 10 × armure (au moins 100 = 5 s).
    execute store result score #hp rvn.tmp run attribute @s minecraft:generic.max_health get
    execute store result score #ar rvn.tmp run attribute @s minecraft:generic.armor get
    scoreboard players set #ch rvn.tmp 1000
    scoreboard players operation #t1 rvn.tmp = #hp rvn.tmp
    scoreboard players set #k rvn.tmp 12
    scoreboard players operation #t1 rvn.tmp *= #k rvn.tmp
    scoreboard players operation #ch rvn.tmp -= #t1 rvn.tmp
    scoreboard players operation #t1 rvn.tmp = #ar rvn.tmp
    scoreboard players set #k rvn.tmp 30
    scoreboard players operation #t1 rvn.tmp *= #k rvn.tmp
    scoreboard players operation #ch rvn.tmp -= #t1 rvn.tmp
    scoreboard players set #k rvn.tmp 10
    scoreboard players operation #ch rvn.tmp /= #k rvn.tmp
    execute if score #ch rvn.tmp matches ..14 run scoreboard players set #ch rvn.tmp 15
    execute if score #ch rvn.tmp matches 96.. run scoreboard players set #ch rvn.tmp 95
    scoreboard players set #du rvn.tmp 600
    scoreboard players operation #t1 rvn.tmp = #hp rvn.tmp
    scoreboard players set #k rvn.tmp 4
    scoreboard players operation #t1 rvn.tmp *= #k rvn.tmp
    scoreboard players operation #du rvn.tmp -= #t1 rvn.tmp
    scoreboard players operation #t1 rvn.tmp = #ar rvn.tmp
    scoreboard players set #k rvn.tmp 10
    scoreboard players operation #t1 rvn.tmp *= #k rvn.tmp
    scoreboard players operation #du rvn.tmp -= #t1 rvn.tmp
    execute if score #du rvn.tmp matches ..99 run scoreboard players set #du rvn.tmp 100
    execute store result score #r rvn.tmp run random value 1..100
    scoreboard players set @s rvn.uok 0
    execute if score #r rvn.tmp <= #ch rvn.tmp run scoreboard players set @s rvn.uok 1
    scoreboard players operation #ds rvn.tmp = #du rvn.tmp
    scoreboard players set #k rvn.tmp 20
    scoreboard players operation #ds rvn.tmp /= #k rvn.tmp
""")
wfn("usurp/ok", """
    # rvn:usurp/ok — en tant que le Revenant : la possession prend, pour #du ticks.
    scoreboard players operation @s rvn.ust = #du rvn.tmp
    title @s actionbar [{"translate":"rvn.msg.usurp_ok","fallback":"You slip inside. It will hold you %s s (chance was %s%%).","color":"aqua","with":[{"score":{"name":"#ds","objective":"rvn.tmp"},"color":"white"},{"score":{"name":"#ch","objective":"rvn.tmp"},"color":"white"}]}]
""")
wfn("usurp/fail", """
    # rvn:usurp/fail — en tant que le Revenant : l'âme résiste.
    title @s actionbar [{"translate":"rvn.msg.usurp_fail","fallback":"Its soul throws you out (chance was %s%%).","color":"dark_gray","with":[{"score":{"name":"#ch","objective":"rvn.tmp"},"color":"gray"}]}]
    playsound minecraft:entity.vex.hurt player @s ~ ~ ~ 1 0.6
""")
L("rvn.msg.usurp_ok", "You slip inside. It will hold you %s s (chance was %s%%).", "Tu te glisses dedans. Elle te gardera %s s (chances : %s %%).")
L("rvn.msg.usurp_fail", "Its soul throws you out (chance was %s%%).", "Son âme te rejette (chances : %s %%).")
hook("load", "\n".join(["scoreboard objectives add rvn.uok dummy", "scoreboard objectives add rvn.ust dummy"]))
hook("tick/player", "execute if entity @s[tag=rvn.possessing] if score @s rvn.ust matches 1.. run scoreboard players remove @s rvn.ust 1")

# debug
hook("debug", 'tellraw @s ["",{"text":"Lobby ","color":"#E8E1CF"},{"text":"[Rebuild my lobby]","color":"dark_aqua","clickEvent":{"action":"run_command","value":"/function rvn:debug/lobby"}}," ",{"text":"[Compass]","color":"dark_aqua","clickEvent":{"action":"run_command","value":"/function rvn:altar/compass"}}]')

# --------------------------------------------------------------------- 6. un texte de secours partout
_rx = re.compile(r'"translate":\s*"([a-z0-9_.]+)"(?!\s*,\s*"fallback")')
for _root, _d, _files in os.walk(os.path.join(DP, "data", NS, "function")):
    for _fn in _files:
        _p = os.path.join(_root, _fn)
        _s = open(_p, encoding="utf-8").read()
        _t = _rx.sub(lambda m: m.group(0) + (',"fallback":' + json.dumps(LANG["en_us"][m.group(1)], ensure_ascii=False)
                                              if m.group(1) in LANG["en_us"] else ""), _s)
        if _t != _s:
            open(_p, "w", encoding="utf-8", newline="\n").write(_t)
