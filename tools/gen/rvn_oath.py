# ===========================================================================
# 4 ter. Les Serments — le « choix de classe » du Revenant (exécuté DANS rvn_build.py)
# ===========================================================================
# Idée : jusqu'au palier d'Emprise 2, tous les Revenants se ressemblent. Au Seuil, chacun prête
# UN serment parmi quatre (nœuds exclusifs de l'arbre, voir rvn_v2.py) :
#   Fer (le Tyran)       · tenir la ligne     · signature : Carapace de soupirs
#   Ombres (le Nécromant)· la Légion          · signature : Ralliement
#   Voile (le Passeur)   · mobilité, royaume  · signature : Pas du voile
#   Veille (le Gardien)  · soutenir le groupe · signature : Rempart d'âmes
# Les quatre signatures sont sur la MÊME touche (active 2, debout) : on n'en a jamais qu'une.
# Un serment se renie à l'Autel (100 âmes déposées) : l'arbre est remis à zéro, points rendus.

OATH_INFO = [
    ("iron", "iron",
     "§f§lOATH OF IRON §8· §7The Tyrant\n§fRole §8→ §7front line, duels\n§fSignature §8→ §7Shell of Sighs\n§fBranch §8→ §7Grasp, Judgment, Forge\n§fPrice §8→ §cone shadow at a time",
     "§f§lSERMENT DU FER §8· §7Le Tyran\n§fRôle §8→ §7première ligne, duels\n§fSignature §8→ §7Carapace de soupirs\n§fBranche §8→ §7Étreinte, Jugement, Forge\n§fPrix §8→ §cune seule ombre à la fois"),
    ("shadow", "shadow",
     "§5§lOATH OF SHADOWS §8· §7The Necromancer\n§fRole §8→ §7an army of shadows\n§fSignature §8→ §7Rally\n§fBranch §8→ §7wider Legion, dusk shadows, King of Graves\n§fGift §8→ §7knight shadows, +1 shadow at once",
     "§5§lSERMENT DES OMBRES §8· §7Le Nécromant\n§fRôle §8→ §7une armée d'ombres\n§fSignature §8→ §7Ralliement\n§fBranche §8→ §7Légion élargie, ombres du crépuscule, Roi des tombes\n§fDon §8→ §7ombres-chevaliers, +1 ombre en même temps"),
    ("veil", "realm",
     "§6§lOATH OF THE VEIL §8· §7The Ferryman\n§fRole §8→ §7mobility, the realm\n§fSignature §8→ §7Veil Step\n§fBranch §8→ §7Throne, Night Harvest, Sovereign\n§fGift §8→ §7crossing the veil is free",
     "§6§lSERMENT DU VOILE §8· §7Le Passeur\n§fRôle §8→ §7mobilité, le royaume\n§fSignature §8→ §7Pas du voile\n§fBranche §8→ §7Trône, Moisson nocturne, Souverain\n§fDon §8→ §7passer le voile est gratuit"),
    ("vigil", "soul",
     "§b§lOATH OF THE VIGIL §8· §7The Keeper\n§fRole §8→ §7protect your allies\n§fSignature §8→ §7Soul Bulwark\n§fBranch §8→ §7Pact, Reprieve, Lantern, Beacon\n§fGift §8→ §7your allies' kills feed you too (Pact)",
     "§b§lSERMENT DE LA VEILLE §8· §7Le Gardien\n§fRôle §8→ §7protéger tes alliés\n§fSignature §8→ §7Rempart d'âmes\n§fBranche §8→ §7Pacte, Sursis, Lanterne, Phare\n§fDon §8→ §7les kills de tes alliés te nourrissent aussi (Pacte)"),
    ("shroud", "shadow",
     "§3§lOATH OF THE SHROUD §8· §7The Wraith\n§fRole §8→ §7assassin, strike from the dark\n§fSignature §8→ §7Shadowmeld\n§fBranch §8→ §7Unseen Edge, Death Mark, Phantom Step, Severance\n§fGift §8→ §7your first blow from the shadows: +6 damage",
     "§3§lSERMENT DU LINCEUL §8· §7Le Spectre\n§fRôle §8→ §7assassin, frapper depuis le noir\n§fSignature §8→ §7Fondu dans l'ombre\n§fBranche §8→ §7Lame invisible, Marque funèbre, Pas fantôme, Sentence\n§fDon §8→ §7ton premier coup sorti de l'ombre : +6 dégâts"),
]

# --- Le pouvoir « vitrine » : visible sur l'écran d'origine, il ne fait rien d'autre que raconter.
power("oaths", {
    "type": "apoli:simple",
    "name": T("rvn.power.oaths.name", "§6The Five Oaths", "§6Les Cinq Serments"),
    "description": dict(T("rvn.power.oaths.desc",
        "When your Dominion reaches its second tier, your Altar opens the Threshold. There you swear one oath, and it shapes all you will become. Hover the badges to read them.",
        "Quand ton Emprise atteint son deuxième palier, ton Autel ouvre le Seuil. Tu y prêtes un serment, et il façonne tout ce que tu deviendras. Survole les badges pour les lire."),
        color=BONE),
    "badges": [badge(f"rvn.badge.oath_{k}", en, fr, spr) for (k, spr, en, fr) in OATH_INFO] + [
        badge("rvn.badge.oath_rule",
              "§6§lTHE THRESHOLD\n§fWhen §8→ §7Dominion 2 (an oath costs 4 points)\n§fWhere §8→ §7Path tree, key K\n§fSignature key §8→ §7secondary, standing\n§fRenounce §8→ §7at the Altar, 100 banked souls, points refunded\n§fOne per world §8→ §7only one player can be the Revenant",
              "§6§lLE SEUIL\n§fQuand §8→ §7Emprise 2 (un serment coûte 4 points)\n§fOù §8→ §7arbre des Voies, touche K\n§fTouche signature §8→ §7active 2, debout\n§fRenier §8→ §7à l'Autel, 100 âmes déposées, points rendus\n§fUn par monde §8→ §7un seul joueur peut être Revenant", "oath")],
})

# --- La file « renier » : une fonction ne peut pas lancer une action Apoli, alors elle pose un
# score (rvn.respec) que ce pouvoir surveille. Même technique que la Légion (rvn.q1..q7).
power("oath_queue", {
    "type": "apoli:action_over_time", "hidden": True, "interval": 5,
    "condition": score("rvn.respec", ">=", 1),
    "entity_action": seq(
        {"type": "apoli:reset_skills", "tree": f"{NS}:revenant", "refund": True},
        # rvn.respec = 2 (réinitialisation complète, menu de debug) : on retire aussi les points.
        {"type": "apoli:if_else", "condition": score("rvn.respec", ">=", 2),
         "if_action": {"type": "apoli:add_skill_points", "skill_tree": f"{NS}:revenant", "points": -100000}},
        cmd("scoreboard players set @s rvn.respec 0"),
        cmd('title @s actionbar {"translate":"rvn.msg.renounced","fallback":"Your oath is broken. The Threshold opens again (key K).","color":"gold"}')),
})
L("rvn.msg.renounced", "Your oath is broken. The Threshold opens again (key K).",
  "Ton serment est rompu. Le Seuil s'ouvre à nouveau (touche K).")

wfn("oath/threshold", """
    # rvn:oath/threshold — le palier 2 vient d'être atteint : le Seuil s'ouvre.
    tellraw @s ["\\n",{"translate":"rvn.msg.threshold1","fallback":"The Threshold opens.","color":"gold","bold":true}]
    tellraw @s {"translate":"rvn.msg.threshold2","fallback":"Five oaths wait beyond it: Iron, Shadows, Veil, Vigil, Shroud. Press K and swear one.","color":"#E8E1CF","italic":true}
    playsound minecraft:block.beacon.activate player @s ~ ~ ~ 0.6 0.5
    playsound minecraft:entity.warden.heartbeat player @s ~ ~ ~ 1 0.6
    particle minecraft:soul ~ ~1 ~ 1.5 1 1.5 0.02 40
""")
L("rvn.msg.threshold1", "The Threshold opens.", "Le Seuil s'ouvre.")
L("rvn.msg.threshold2", "Five oaths wait beyond it: Iron, Shadows, Veil, Vigil, Shroud. Press K and swear one.",
  "Cinq serments t'y attendent : le Fer, les Ombres, le Voile, la Veille, le Linceul. Touche K, et prête-en un.")

wfn("oath/renounce", """
    # rvn:oath/renounce — bouton de l'Autel. Coûte 100 âmes déposées ; rvn:oath_queue fait le reste.
    execute unless score @s rvn.bank matches 100.. run return run tellraw @s {"translate":"rvn.msg.poor","fallback":"Not enough banked souls.","color":"red"}
    scoreboard players remove @s rvn.bank 100
    # Les ombres d'un serment rompu retournent à l'Ossuaire.
    function rvn:legion/dismiss
    scoreboard players set @s rvn.respec 1
    playsound minecraft:block.chain.break player @s ~ ~ ~ 1 0.5
    particle minecraft:large_smoke ~ ~1 ~ 0.5 0.8 0.5 0.02 30
""")

# ----------------------------------------------------------------------------- Ombres : Ralliement
power("oath/rally", {
    "type": "apoli:active_self",
    "name": T("rvn.power.rally.name", "§5Rally", "§5Ralliement"),
    "description": dict(T("rvn.power.rally.desc",
        "One word from the Necromancer and every shadow turns its head. They return to your side and fight as one.",
        "Un mot du Nécromant, et chaque ombre tourne la tête. Elles reviennent à tes côtés et frappent comme une seule."), color=BONE),
    "badges": [badge("rvn.badge.rally",
        "§5§lRALLY\n§fKey §8→ §7secondary, standing\n§fEffect §8→ §7your shadows teleport to you\n§fBuff §8→ §7Strength I + Speed I, 8 s\n§fCooldown §8→ §720 s",
        "§5§lRALLIEMENT\n§fTouche §8→ §7active 2, debout\n§fEffet §8→ §7tes ombres se téléportent à toi\n§fBonus §8→ §7Force I + Vitesse I, 8 s\n§fRecharge §8→ §720 s", "shadow")],
    "key": key("secondary"), "cooldown": 400,
    "hud_render": {"should_render": True, "sprite_location": "apoli:textures/gui/resource_bar.png", "icon_index": 3},
    "condition": NOT_SNEAK(),
    "entity_action": cmd(f"function {NS}:oath/rally"),
})
wfn("oath/rally", """
    # rvn:oath/rally — toutes MES ombres viennent à moi, renforcées 8 s.
    scoreboard players operation #me rvn.tmp = @s rvn.id
    execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run tag @s add rvn.rally
    execute unless entity @e[tag=rvn.rally] run return run title @s actionbar {"translate":"rvn.msg.no_shadow","fallback":"No shadow walks with you.","color":"#B49AF0"}
    execute as @e[tag=rvn.rally] at @s run particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.6 0.3 0.03 10
    tp @e[tag=rvn.rally] @s
    effect give @e[tag=rvn.rally] minecraft:strength 8 0
    effect give @e[tag=rvn.rally] minecraft:speed 8 0
    execute at @s run particle minecraft:sculk_soul ~ ~1 ~ 1 0.6 1 0.05 30
    playsound minecraft:entity.warden.roar player @a ~ ~ ~ 0.4 1.8
    tag @e[tag=rvn.rally] remove rvn.rally
""")
L("rvn.msg.no_shadow", "No shadow walks with you.", "Aucune ombre ne marche avec toi.")

# ----------------------------------------------------------------------------- Voile : Pas du voile
power("oath/step", {
    "type": "apoli:active_self",
    "name": T("rvn.power.step.name", "§6Veil Step", "§6Pas du voile"),
    "description": dict(T("rvn.power.step.desc",
        "For the Ferryman the world is only a curtain. You step behind it, and out again a little further on.",
        "Pour le Passeur, le monde n'est qu'un rideau. Tu passes derrière, et tu ressors un peu plus loin."), color=BONE),
    "badges": [badge("rvn.badge.step",
        "§6§lVEIL STEP\n§fKey §8→ §7secondary, standing\n§fDistance §8→ §78 blocks ahead (14 with Mistwalker)\n§fWalls §8→ §7stops before them, never through\n§fCost §8→ §71 carried soul (free with Mistwalker)\n§fCooldown §8→ §78 s",
        "§6§lPAS DU VOILE\n§fTouche §8→ §7active 2, debout\n§fDistance §8→ §78 blocs devant (14 avec Marche-brume)\n§fMurs §8→ §7s'arrête devant, jamais à travers\n§fCoût §8→ §71 âme portée (gratuit avec Marche-brume)\n§fRecharge §8→ §78 s", "realm")],
    "key": key("secondary"), "cooldown": 160,
    "hud_render": {"should_render": True, "sprite_location": "apoli:textures/gui/resource_bar.png", "icon_index": 3},
    "condition": NOT_SNEAK(),
    "entity_action": cmd(f"function {NS}:oath/step"),
})
# Les blocs qu'on peut traverser (l'air, les herbes, la neige fine...). Pas la lave, pas le feu.
wjson(f"data/{NS}/tags/block/passable.json", {"values": [
    "#minecraft:air", "minecraft:short_grass", "minecraft:tall_grass", "minecraft:fern", "minecraft:large_fern",
    "minecraft:dead_bush", "minecraft:snow", "minecraft:vine", "minecraft:glow_lichen", "minecraft:light",
    "minecraft:hanging_roots", "minecraft:crimson_roots", "minecraft:warped_roots", "minecraft:nether_sprouts",
    "minecraft:water", "#minecraft:small_flowers"]})
MAXD = 14
scan = []
for d_ in range(1, MAXD + 1):
    # Le premier pas bloqué (pieds OU tête) : on retient sa distance dans #blk.
    scan.append(f"    execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^{d_} "
                f"unless block ~ ~ ~ #rvn:passable run scoreboard players set #blk rvn.tmp {d_}")
    scan.append(f"    execute if score #blk rvn.tmp matches 0 rotated ~ 0 positioned ^ ^ ^{d_} "
                f"unless block ~ ~1 ~ #rvn:passable run scoreboard players set #blk rvn.tmp {d_}")
go = [f"    execute if score #tgt rvn.tmp matches {d_} rotated ~ 0 positioned ^ ^ ^{d_} run tp @s ~ ~ ~"
      for d_ in range(MAXD, 0, -1)]
wfn("oath/step", "\n".join([
    "    # rvn:oath/step — un pas à travers le voile, droit devant (à l'horizontale).",
    "    # On cherche le premier bloc qui gêne ; on s'arrête juste avant : jamais à travers un mur",
    "    # (en multijoueur, personne ne doit pouvoir entrer chez les autres en passant le voile).",
    "    execute unless entity @s[tag=rvn.p_mist] unless score @s rvn.souls matches 1.. run return run title @s actionbar {\"translate\":\"rvn.msg.step_poor\",\"fallback\":\"The veil asks for a soul.\",\"color\":\"#E0B054\"}",
    "    scoreboard players set #max rvn.tmp 8",
    "    execute if entity @s[tag=rvn.p_mist] run scoreboard players set #max rvn.tmp 14",
    "    scoreboard players set #blk rvn.tmp 0",
    ] + scan + [
    "    # Cible = juste avant le blocage, ou la portée maximale.",
    "    scoreboard players operation #tgt rvn.tmp = #max rvn.tmp",
    "    execute if score #blk rvn.tmp matches 1.. if score #blk rvn.tmp <= #max rvn.tmp run scoreboard players operation #tgt rvn.tmp = #blk rvn.tmp",
    "    execute if score #blk rvn.tmp matches 1.. if score #blk rvn.tmp <= #max rvn.tmp run scoreboard players remove #tgt rvn.tmp 1",
    "    execute if score #tgt rvn.tmp matches ..0 run return run title @s actionbar {\"translate\":\"rvn.msg.step_wall\",\"fallback\":\"Something blocks the veil.\",\"color\":\"#E0B054\"}",
    "    particle minecraft:reverse_portal ~ ~1 ~ 0.3 0.6 0.3 0.05 25",
    "    execute unless entity @s[tag=rvn.p_mist] run scoreboard players remove @s rvn.souls 1",
    ] + go + [
    "    particle minecraft:soul ~ ~1 ~ 0.3 0.6 0.3 0.03 15",
    "    playsound minecraft:entity.enderman.teleport player @a ~ ~ ~ 0.5 0.6",
]))
L("rvn.msg.step_poor", "The veil asks for a soul.", "Le voile demande une âme.")
L("rvn.msg.step_wall", "Something blocks the veil.", "Quelque chose bloque le voile.")

# ----------------------------------------------------------------------------- Veille : Rempart d'âmes
power("oath/bulwark", {
    "type": "apoli:active_self",
    "name": T("rvn.power.bulwark.name", "§bSoul Bulwark", "§bRempart d'âmes"),
    "description": dict(T("rvn.power.bulwark.desc",
        "You spend the souls you carry like a cloak thrown over the living. For a few breaths, those around you are made of iron too.",
        "Tu dépenses les âmes que tu portes comme on jette un manteau sur les vivants. Le temps de quelques souffles, ceux qui t'entourent sont faits de fer eux aussi."), color=BONE),
    "badges": [badge("rvn.badge.bulwark",
        "§b§lSOUL BULWARK\n§fKey §8→ §7secondary, standing\n§fWho §8→ §7every player within 8 blocks, you included\n§fShield §8→ §7Absorption II (4 hearts) 10 s\n§fGuard §8→ §7Resistance I 5 s\n§fCost §8→ §75 carried souls\n§fCooldown §8→ §730 s",
        "§b§lREMPART D'ÂMES\n§fTouche §8→ §7active 2, debout\n§fQui §8→ §7chaque joueur à 8 blocs, toi compris\n§fBouclier §8→ §7Absorption II (4 cœurs) 10 s\n§fGarde §8→ §7Résistance I 5 s\n§fCoût §8→ §75 âmes portées\n§fRecharge §8→ §730 s", "soul")],
    "key": key("secondary"), "cooldown": 600,
    "hud_render": {"should_render": True, "sprite_location": "apoli:textures/gui/resource_bar.png", "icon_index": 3},
    "condition": AND(NOT_SNEAK(), score("rvn.souls", ">=", 5)),
    "entity_action": cmd(f"function {NS}:oath/bulwark"),
})
wfn("oath/bulwark", """
    # rvn:oath/bulwark — un bouclier pour tous les joueurs proches (5 âmes portées).
    scoreboard players remove @s rvn.souls 5
    effect give @a[distance=..8] minecraft:absorption 10 1
    effect give @a[distance=..8] minecraft:resistance 5 0
    execute as @a[distance=..8] at @s run particle minecraft:soul_fire_flame ~ ~1 ~ 0.4 0.7 0.4 0.02 15
    particle minecraft:sculk_soul ~ ~0.2 ~ 4 0.1 4 0.01 60
    playsound minecraft:block.beacon.power_select player @a ~ ~ ~ 0.8 1.4
""")

# ----------------------------------------------------------------------------- Veille : le tick
# Ces effets touchent les AUTRES joueurs : ils tournent dans rvn:tick (fonction de tick du pack),
# pas dans un pouvoir. Ainsi l'ordre est sûr : on lit les kills des alliés, puis on remet à zéro.
wfn("oath/tick", """
    # rvn:oath/tick — chaque tick, pour tout le monde.
    # Pacte : les kills des alliés proches nourrissent le Gardien. rvn.mk compte les créatures tuées.
    execute as @a[tag=rvn.p_pact] at @s run function rvn:oath/pact
    scoreboard players reset @a rvn.mk
    # Toutes les 10 ticks : Sursis. Toutes les 40 : Lanterne et Ombres gardiennes. Toutes les 200 : Phare.
    execute store result score #ot rvn.tmp run time query gametime
    scoreboard players operation #o10 rvn.tmp = #ot rvn.tmp
    scoreboard players set #10 rvn.tmp 10
    scoreboard players operation #o10 rvn.tmp %= #10 rvn.tmp
    execute if score #o10 rvn.tmp matches 0 run scoreboard players remove @a[scores={rvn.rpcd=1..}] rvn.rpcd 10
    execute if score #o10 rvn.tmp matches 0 as @a[tag=rvn.p_reprieve] at @s run function rvn:oath/reprieve
    scoreboard players operation #o40 rvn.tmp = #ot rvn.tmp
    scoreboard players operation #o40 rvn.tmp %= #40 rvn.tmp
    execute if score #o40 rvn.tmp matches 0 as @a[tag=rvn.p_lantern] at @s run effect give @e[type=#rvn:hostile,distance=..16] minecraft:glowing 3 0 true
    execute if score #o40 rvn.tmp matches 0 as @e[tag=rvn.shadow,tag=rvn.guard] at @s run effect give @a[distance=..5] minecraft:resistance 3 0 true
    scoreboard players set #200 rvn.tmp 200
    scoreboard players operation #o200 rvn.tmp = #ot rvn.tmp
    scoreboard players operation #o200 rvn.tmp %= #200 rvn.tmp
    execute if score #o200 rvn.tmp matches 0 as @a[tag=rvn.p_beacon] at @s run effect give @a[distance=0.1..8] minecraft:regeneration 5 0 true
""")
wfn("oath/pact", """
    # rvn:oath/pact — en tant que le Gardien : chaque créature tuée par un allié à 16 blocs = +1 âme.
    scoreboard players set #pk rvn.tmp 0
    execute as @a[distance=0.1..16,scores={rvn.mk=1..}] run scoreboard players operation #pk rvn.tmp += @s rvn.mk
    execute if score #pk rvn.tmp matches 0 run return 0
    scoreboard players operation @s rvn.souls += #pk rvn.tmp
    function rvn:souls/clamp
    particle minecraft:sculk_soul ~ ~1.5 ~ 0.2 0.2 0.2 0.02 4
""")
wfn("oath/reprieve", """
    # rvn:oath/reprieve — en tant que le Gardien : un allié à 12 blocs sous 3 cœurs (6 PV) ?
    # 5 âmes portées, et il tient debout. Chaque allié ne peut être sauvé qu'une fois par minute.
    execute unless score @s rvn.souls matches 5.. run return 0
    execute as @a[distance=0.1..12] store result score @s rvn.hp run data get entity @s Health
    execute as @a[distance=0.1..12,scores={rvn.hp=..6}] unless score @s rvn.rpcd matches 1.. run tag @s add rvn.save
    tag @a[tag=rvn.save,limit=1,sort=nearest] add rvn.saved
    tag @a remove rvn.save
    execute unless entity @a[tag=rvn.saved] run return 0
    scoreboard players remove @s rvn.souls 5
    effect give @a[tag=rvn.saved] minecraft:regeneration 5 1
    effect give @a[tag=rvn.saved] minecraft:resistance 3 1
    scoreboard players set @a[tag=rvn.saved] rvn.rpcd 1200
    execute as @a[tag=rvn.saved] at @s run particle minecraft:soul_fire_flame ~ ~1 ~ 0.4 0.8 0.4 0.03 25
    execute as @a[tag=rvn.saved] at @s run playsound minecraft:item.totem.use player @a ~ ~ ~ 0.4 1.6
    title @a[tag=rvn.saved] actionbar {"translate":"rvn.msg.reprieved","fallback":"A Revenant holds you back from death.","color":"#6FECDE"}
    tag @a remove rvn.saved
""")
L("rvn.msg.reprieved", "A Revenant holds you back from death.", "Un Revenant te retient au bord de la mort.")
