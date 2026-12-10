# ===========================================================================
# 4 septies. L'Appel — être invoqué par les vivants (exécuté DANS rvn_build.py, après rvn_spirit.py)
# ===========================================================================
# Le récit : derrière le voile, le Revenant MURMURE. Il promet la puissance à qui prononcera son nom.
# Les vivants qui l'entendent dressent un cercle et l'appellent. S'ils disent son VRAI nom, le pacte
# les lie : il vient, et tient sa promesse. S'ils se trompent de nom, rien ne le retient : il vient
# quand même, libre, et l'âme de l'invocateur lui est due. Avec elle, il trempe son Enveloppe.
#
# Pour les AUTRES joueurs (pas besoin d'être opérateur, rien que du vanilla) :
#   1. allumer un FEU DE CAMP DES ÂMES (soul campfire) ;
#   2. écrire un nom sur du PAPIER (ou une étiquette) à l'enclume ;
#   3. le jeter (Q) dans le feu. Le prix : le feu prend 3 cœurs à l'invocateur.
# Pour le Revenant :
#   - l'appel arrive dans le chat, avec [Répondre] / [Refuser], et une pastille de 60 s sur le HUD ;
#   - répondre traverse le voile jusqu'au cercle, d'où qu'il soit, MÊME pendant sa reformation
#     (être appelé est la seule façon de revenir plus tôt) ;
#   - à l'Autel, « Murmurer » (20 âmes déposées) souffle à tous les vivants une moitié de son nom.
# Vrai nom  → Pacte : l'invocateur reçoit Force, Résistance et Régénération 5 min ; le Revenant, 10 âmes.
# Faux nom  → Trahison : l'invocateur brille, s'affaiblit et ralentit ; s'il est tué dans la minute,
#             le Revenant gagne 25 âmes et un cran de « Trempe d'âme » (+1 dégât, 5 crans au plus).
# Le nom vrai d'un Revenant : rvn.name (0..11) → NAMES (rvn_build.py), tiré quand on prend l'origine.

CALL_ITEMS = ("paper", "name_tag")


def _named(n):
    """Condition NBT : l'objet au sol porte exactement ce nom (nom d'enclume = texte JSON « "Nom" »)."""
    return "{Item:{components:{\"minecraft:custom_name\":'\"%s\"'}}}" % n


scan = ["    # rvn:call/item — en tant qu'un objet posé dans un feu de camp des âmes. Quel nom porte-t-il ?",
        "    execute if data entity @s Item.components.\"minecraft:custom_data\".rvn_scroll run return 0",
        "    scoreboard players set #cn rvn.tmp -2",
        "    execute if data entity @s Item.components.\"minecraft:custom_name\" run scoreboard players set #cn rvn.tmp -1"]
scan += [f"    execute if entity @s[nbt={_named(n)}] run scoreboard players set #cn rvn.tmp {i}" for i, n in enumerate(NAMES)]
scan += ["    # pas de nom du tout : ce n'est qu'un papier qui brûle",
         "    execute if score #cn rvn.tmp matches -2 run return 0",
         "    # l'invocateur : le vivant le plus proche (pas un Revenant)",
         "    tag @a remove rvn.caller_new",
         "    tag @p[distance=..8,tag=!rvn.is_rvn] add rvn.caller_new",
         "    execute unless entity @a[tag=rvn.caller_new] run return 0",
         "    execute unless entity @p[tag=rvn.caller_new,advancements={rvn:calling/s1=true,rvn:calling/s2=true,rvn:calling/s3=true}] run tellraw @p[tag=rvn.caller_new] {\"translate\":\"rvn.call.unread\",\"color\":\"dark_gray\",\"italic\":true}",
         "    execute unless entity @p[tag=rvn.caller_new,advancements={rvn:calling/s1=true,rvn:calling/s2=true,rvn:calling/s3=true}] run return run tag @a remove rvn.caller_new",
         "    function rvn:call/open",
         "    kill @s"]
wfn("call/item", "\n".join(scan))

wfn("call/open", """
    # rvn:call/open — à l'endroit du cercle : on pose la marque, on fait payer, on prévient le Revenant.
    kill @e[type=minecraft:marker,tag=rvn.circle]
    summon minecraft:marker ~ ~ ~ {Tags:["rvn.circle"]}
    tag @a remove rvn.caller
    tag @a remove rvn.forfeit
    tag @a[tag=rvn.caller_new] add rvn.caller
    tag @a remove rvn.caller_new
    damage @p[tag=rvn.caller] 6 minecraft:magic
    particle minecraft:soul_fire_flame ~ ~0.5 ~ 0.4 0.6 0.4 0.03 60
    particle minecraft:sculk_soul ~ ~1 ~ 0.6 1 0.6 0.02 30
    playsound minecraft:ambient.soul_sand_valley.mood block @a ~ ~ ~ 2 0.6
    # vrai nom ? (#cn = numéro du nom, -1 = un nom faux)
    scoreboard players set #ok rvn.tmp 0
    execute as @a[scores={rvn.id=1..}] if score @s rvn.name = #cn rvn.tmp run scoreboard players set #ok rvn.tmp 1
    execute if score #ok rvn.tmp matches 1 as @a[scores={rvn.id=1..}] if score @s rvn.name = #cn rvn.tmp run function rvn:call/ring {k:1}
    execute if score #ok rvn.tmp matches 0 as @a[scores={rvn.id=1..}] run function rvn:call/ring {k:2}
    execute unless entity @a[scores={rvn.call=1..}] run tellraw @a[tag=rvn.caller] {"translate":"rvn.call.silence","fallback":"The fire burns your name away. Only silence answers.","color":"dark_gray","italic":true}
    execute unless entity @a[scores={rvn.call=1..}] run kill @e[type=minecraft:marker,tag=rvn.circle]
""")
L("rvn.call.silence", "The fire burns your name away. Only silence answers.", "Le feu consume ton nom. Seul le silence répond.")
wfn("call/ring", """
    # rvn:call/ring {k} — en tant que le Revenant : quelqu'un l'appelle (1 = son vrai nom, 2 = un nom faux).
    $scoreboard players set @s rvn.call $(k)
    scoreboard players set @s rvn.callt 1200
    playsound minecraft:block.bell.resonate player @s ~ ~ ~ 1 0.5
    tellraw @s ["\\n",{"translate":"rvn.call.head","fallback":"A CALL THROUGH THE VEIL","color":"#6FECDE","bold":true}]
    execute if score @s rvn.call matches 1 run tellraw @s [{"translate":"rvn.call.true","fallback":"%s speaks your true name. The pact will bind you both.","color":"gray","with":[{"selector":"@p[tag=rvn.caller]","color":"white"}]}]
    execute if score @s rvn.call matches 2 run tellraw @s [{"translate":"rvn.call.false","fallback":"%s calls you by a name that is not yours. Nothing will hold you.","color":"gray","with":[{"selector":"@p[tag=rvn.caller]","color":"white"}]}]
    tellraw @s [{"translate":"rvn.call.answer","fallback":"[Answer]","color":"dark_aqua","bold":true,"clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 71"},"hoverEvent":{"action":"show_text","contents":{"translate":"rvn.call.answer_h","fallback":"Cross the veil to the circle, from anywhere, even while reforming."}}},"   ",{"translate":"rvn.call.refuse","fallback":"[Refuse]","color":"dark_gray","clickEvent":{"action":"run_command","value":"/trigger rvn.menu set 72"}}]
""")
L("rvn.call.head", "A CALL THROUGH THE VEIL", "UN APPEL À TRAVERS LE VOILE")
L("rvn.call.true", "%s speaks your true name. The pact will bind you both.", "%s prononce ton vrai nom. Le pacte vous liera tous les deux.")
L("rvn.call.false", "%s calls you by a name that is not yours. Nothing will hold you.", "%s t'appelle d'un nom qui n'est pas le tien. Rien ne te retiendra.")
L("rvn.call.answer", "[Answer]", "[Répondre]")
L("rvn.call.answer_h", "Cross the veil to the circle, from anywhere, even while reforming.",
  "Traverser le voile jusqu'au cercle, d'où que tu sois, même pendant ta reformation.")
L("rvn.call.refuse", "[Refuse]", "[Refuser]")

wfn("call/answer", """
    # rvn:call/answer — en tant que le Revenant ; rvn.menu = 71 (répondre) ou 72 (refuser).
    execute if score @s rvn.menu matches 72 run function rvn:call/close
    execute if score @s rvn.menu matches 72 run return run scoreboard players set @s rvn.menu 0
    scoreboard players set @s rvn.menu 0
    execute unless score @s rvn.call matches 1.. run return run tellraw @s {"translate":"rvn.call.gone","fallback":"The call has faded.","color":"dark_gray"}
    execute if score @s rvn.call matches 3 run return run function rvn:npc/answer
    execute unless entity @e[type=minecraft:marker,tag=rvn.circle] run return run function rvn:call/close
    # on garde « là où j'étais » si l'on part du monde
    execute unless dimension rvn:ashen_reach store result storage rvn:tmp id.id int 1 run scoreboard players get @s rvn.id
    execute unless dimension rvn:ashen_reach run function rvn:veil/save with storage rvn:tmp id
    scoreboard players set @s rvn.reform 0
    tag @s remove rvn.at_altar
    execute at @e[type=minecraft:marker,tag=rvn.circle,limit=1] run tp @s ~ ~0.5 ~
    execute at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.6 1 0.6 0.05 60
    execute at @s run playsound minecraft:entity.warden.emerge player @a ~ ~ ~ 1.5 0.8
    effect give @s minecraft:slow_falling 3 0 true
    execute if score @s rvn.call matches 1 run function rvn:call/pact
    execute if score @s rvn.call matches 2 run function rvn:call/betray
    advancement grant @s only rvn:revenant/called
    scoreboard players set @s rvn.call 0
    scoreboard players set @s rvn.callt 0
    kill @e[type=minecraft:marker,tag=rvn.circle]
""")
L("rvn.call.gone", "The call has faded.", "L'appel s'est éteint.")
wfn("call/close", """
    # rvn:call/close — refus ou appel expiré.
    tellraw @a[tag=rvn.caller] {"translate":"rvn.call.nothing","fallback":"The fire gutters. Nothing came.","color":"dark_gray","italic":true}
    tag @a remove rvn.caller
    scoreboard players set @s rvn.call 0
    scoreboard players set @s rvn.callt 0
    kill @e[type=minecraft:marker,tag=rvn.circle]
""")
L("rvn.call.nothing", "The fire gutters. Nothing came.", "Le feu vacille. Rien n'est venu.")
wfn("call/pact", """
    # rvn:call/pact — le vrai nom : la promesse est tenue.
    effect give @a[tag=rvn.caller] minecraft:strength 300 0
    effect give @a[tag=rvn.caller] minecraft:resistance 300 0
    effect give @a[tag=rvn.caller] minecraft:regeneration 30 1
    tellraw @a[tag=rvn.caller] [{"translate":"rvn.call.kept","fallback":"It came, and it kept its promise. Power runs through you.","color":"#6FECDE","italic":true}]
    scoreboard players add @s rvn.souls 10
    function rvn:souls/clamp
    title @s actionbar {"translate":"rvn.call.tithe","fallback":"Bound by your name. The pact pays you 10 souls.","color":"#6FECDE"}
    tag @a remove rvn.caller
""")
L("rvn.call.kept", "It came, and it kept its promise. Power runs through you.", "Il est venu, et il a tenu sa promesse. La puissance te traverse.")
L("rvn.call.tithe", "Bound by your name. The pact pays you 10 souls.", "Lié par ton nom. Le pacte te paie 10 âmes.")
wfn("call/betray", """
    # rvn:call/betray — un faux nom : le cercle se retourne contre l'invocateur, son âme est due.
    tag @a[tag=rvn.caller] add rvn.forfeit
    effect give @a[tag=rvn.caller] minecraft:glowing 60 0
    effect give @a[tag=rvn.caller] minecraft:weakness 15 1
    effect give @a[tag=rvn.caller] minecraft:slowness 6 1
    tellraw @a[tag=rvn.caller] [{"translate":"rvn.call.wrong","fallback":"That was not its name. Nothing binds it now, and it is looking at you.","color":"dark_red","italic":true}]
    title @s actionbar {"translate":"rvn.call.free","fallback":"Unbound. Their soul is yours for one minute.","color":"dark_red"}
    scoreboard players set @s rvn.forft 1200
    tag @a remove rvn.caller
""")
L("rvn.call.wrong", "That was not its name. Nothing binds it now, and it is looking at you.",
  "Ce n'était pas son nom. Plus rien ne le lie, et il te regarde.")
L("rvn.call.free", "Unbound. Their soul is yours for one minute.", "Libre. Son âme t'appartient pendant une minute.")

# Tuer un invocateur parjure (tag rvn.forfeit) dans la minute : un avancement caché détecte le meurtre.
wjson(f"data/{NS}/advancement/internal/forfeit_kill.json", {
    "criteria": {"k": {"trigger": "minecraft:player_killed_entity", "conditions": {
        "entity": [{"condition": "minecraft:entity_properties", "entity": "this",
                    "predicate": {"type": "minecraft:player", "nbt": "{Tags:[\"rvn.forfeit\"]}"}}]}}},
    "rewards": {"function": f"{NS}:call/forge"}})
wfn("call/forge", """
    # rvn:call/forge — le Revenant a pris l'âme d'un invocateur parjure : il en trempe son Enveloppe.
    advancement revoke @s only rvn:internal/forfeit_kill
    execute unless score @s rvn.forft matches 1.. run return 0
    tag @a remove rvn.forfeit
    scoreboard players set @s rvn.forft 0
    scoreboard players add @s rvn.souls 25
    function rvn:souls/clamp
    execute if score @s rvn.forge matches ..4 run scoreboard players add @s rvn.forge 1
    function rvn:call/forge_apply
    title @s actionbar [{"translate":"rvn.call.forged","fallback":"A false summoner's soul tempers your Vessel (%s/5).","color":"dark_red","with":[{"score":{"name":"@s","objective":"rvn.forge"}}]}]
    playsound minecraft:block.anvil.use player @s ~ ~ ~ 1 0.5
""")
L("rvn.call.forged", "A false summoner's soul tempers your Vessel (%s/5).", "L'âme d'un invocateur parjure trempe ton Enveloppe (%s/5).")
wfn("call/forge_apply", """
    # rvn:call/forge_apply — +1 dégât d'attaque par cran de Trempe d'âme.
    attribute @s minecraft:generic.attack_damage modifier remove rvn:soulforged
    execute store result storage rvn:tmp forge.v int 1 run scoreboard players get @s rvn.forge
    execute if score @s rvn.forge matches 1.. run function rvn:call/forge_m with storage rvn:tmp forge
""")
wfn("call/forge_m", """
    $attribute @s minecraft:generic.attack_damage modifier add rvn:soulforged $(v) add_value
""")

# Le Murmure (bouton 73 de l'Autel) : une moitié du nom, soufflée à tous les vivants.
mur = ["    # rvn:call/whisper — à l'Autel, 20 âmes déposées : souffle aux vivants une moitié de ton nom.",
       "    execute if score @s rvn.bank matches ..19 run return run tellraw @s {\"translate\":\"rvn.msg.poor\",\"fallback\":\"Not enough banked souls.\",\"color\":\"dark_gray\"}",
       "    scoreboard players remove @s rvn.bank 20"]
for i, n in enumerate(NAMES):
    # on montre une lettre sur deux ; les autres sont brouillées (§k)
    shown = "".join(c if (j % 2 == 0 or c == "-") else "§k" + c + "§r§3" for j, c in enumerate(n))
    mur.append(f'    execute if score @s rvn.name matches {i} run tellraw @a[tag=!rvn.is_rvn] '
               f'[{{"translate":"rvn.call.whisper","fallback":"A voice beyond the veil promises power to whoever calls its name: %s","color":"dark_gray","italic":true,"with":[{{"text":"§3{shown}","italic":false}}]}}]')
    mur.append(f'    execute if score @s rvn.name matches {i} run tellraw @a[tag=!rvn.is_rvn] {{"translate":"rvn.call.how","fallback":"(The Scrolls of the Calling tell how.)","color":"dark_gray"}}')
mur.append('    tellraw @s {"translate":"rvn.call.whispered","fallback":"Your whisper slips into the world of the living.","color":"#6FECDE","italic":true}')
wfn("call/whisper", "\n".join(mur))
L("rvn.call.whisper", "A voice beyond the veil promises power to whoever calls its name: %s",
  "Une voix d'au-delà du voile promet la puissance à qui prononcera son nom : %s")
L("rvn.call.how", "(The Scrolls of the Calling tell how.)",
  "(Les parchemins de l'Appel disent comment.)")
L("rvn.call.whispered", "Your whisper slips into the world of the living.", "Ton murmure se glisse dans le monde des vivants.")

hook("load", "\n".join(["scoreboard objectives add rvn.call dummy", "scoreboard objectives add rvn.callt dummy",
                        "scoreboard objectives add rvn.forft dummy", "scoreboard objectives add rvn.forge dummy"]))
hook("tick/player", "\n".join([
    # toutes les secondes : les papiers nommés jetés dans un feu de camp des âmes
    "execute store result score #c rvn.tmp run time query gametime",
    "scoreboard players set #20 rvn.tmp 20",
    "scoreboard players operation #c rvn.tmp %= #20 rvn.tmp",
] + [f"execute if score #c rvn.tmp matches 0 as @e[type=minecraft:item,nbt={{Item:{{id:\"minecraft:{it}\"}}}}] at @s if block ~ ~ ~ minecraft:soul_campfire[lit=true] run function rvn:call/item"
     for it in CALL_ITEMS] + [
    "execute if score @s rvn.callt matches 1.. run scoreboard players remove @s rvn.callt 1",
    "execute if score @s rvn.callt matches 1 run function rvn:call/close",
    "execute if score @s rvn.forft matches 1.. run scoreboard players remove @s rvn.forft 1",
    "execute if score @s rvn.forft matches 1 run tag @a remove rvn.forfeit",
    "tag @s add rvn.is_rvn",
]))
hook("origin/lost", "tag @s remove rvn.is_rvn")
hook("origin/added", "function rvn:call/forge_apply")

wjson(f"data/{NS}/advancement/revenant/called.json", {
    "parent": f"{NS}:revenant/root",
    "display": {"icon": {"id": "minecraft:soul_campfire"},
                "title": T("rvn.adv.called.t", "Someone Said My Name", "Quelqu'un a dit mon nom"),
                "description": dict(T("rvn.adv.called.d", "Answer a call from the world of the living.",
                                      "Répondre à un appel du monde des vivants."), color="#E8E1CF"),
                "frame": "goal", "show_toast": True, "announce_to_chat": False, "hidden": False},
    "criteria": {"granted": {"trigger": "minecraft:impossible"}}})

# Debug : simuler un appel (le cercle apparaît à 5 blocs devant soi), et un papier à son vrai nom.
wfn("debug/call", """
    # rvn:debug/call {k} — 1 = un appel par ton vrai nom, 2 = par un faux nom.
    kill @e[type=minecraft:marker,tag=rvn.circle]
    execute positioned ^ ^ ^5 run summon minecraft:marker ~ ~ ~ {Tags:["rvn.circle"]}
    $function rvn:call/ring {k:$(k)}
""")
wfn("debug/true_name", "\n".join(["    # rvn:debug/true_name — un papier qui porte ton vrai nom (à donner à un ami pour qu'il t'appelle)."] + [
    f"    execute if score @s rvn.name matches {i} run give @s minecraft:paper[minecraft:custom_name='\"{n}\"']" for i, n in enumerate(NAMES)]))
