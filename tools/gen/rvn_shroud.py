# ===========================================================================
# 4 ter bis. Le cinquième serment : le LINCEUL (l'assassin) — exécuté DANS rvn_build.py, après rvn_oath.py
# ===========================================================================
# Le Spectre frappe depuis l'ombre. Les nœuds de l'arbre sont déclarés dans rvn_v2.py (colonne 12-14) ;
# ici, ses pouvoirs et ses fonctions.
#   Signature : Fondu dans l'ombre (active 2, debout) — invisible 6 s ; le premier coup porté
#               depuis l'ombre fait +6 dégâts et te fait réapparaître.
#   Branche   : Lame invisible (+30 % accroupi ou invisible), Marque funèbre (les cibles touchées
#               brillent 8 s, +20 % contre elles — et tes alliés les voient aussi),
#               Pas fantôme (Vitesse II et pas de chute pendant le Fondu),
#               Sentence (+5 dégâts contre une cible sous 30 % de vie),
#               CLÉ « L'Invisible » : le Fondu dure 10 s ; une mise à mort pendant le Fondu le prolonge
#               de 3 s et rend 2 cœurs.
# Pour le multijoueur : rien n'empêche un autre joueur de te voir agir ; la Marque aide le groupe.

MELDED = {"type": "apoli:has_command_tag", "command_tag": "rvn.melded"}
power("oath/meld", {
    "type": "apoli:active_self",
    "name": T("rvn.power.meld.name", "§3Shadowmeld", "§3Fondu dans l'ombre"),
    "description": dict(T("rvn.power.meld.desc",
        "The Wraith does not hide in the dark. It becomes the dark, and the dark has no face.",
        "Le Spectre ne se cache pas dans le noir. Il devient le noir, et le noir n'a pas de visage."), color=BONE),
    "badges": [badge("rvn.badge.meld",
        "§3§lSHADOWMELD\n§fKey §8→ §7secondary, standing\n§fEffect §8→ §7invisible 6 s (10 s with The Unseen)\n§fFirst blow §8→ §c+6 damage§7, you reappear\n§fCooldown §8→ §720 s",
        "§3§lFONDU DANS L'OMBRE\n§fTouche §8→ §7active 2, debout\n§fEffet §8→ §7invisible 6 s (10 s avec L'Invisible)\n§fPremier coup §8→ §c+6 dégâts§7, tu réapparais\n§fRecharge §8→ §720 s", "shadow")],
    "key": key("secondary"), "cooldown": 400,
    "condition": NOT_SNEAK(),
    "entity_action": cmd(f"function {NS}:shroud/meld"),
})
wfn("shroud/meld", """
    # rvn:shroud/meld — le Revenant se fond dans l'ombre.
    scoreboard players set @s rvn.meld 120
    execute if entity @s[tag=rvn.p_wraith] run scoreboard players set @s rvn.meld 200
    tag @s add rvn.melded
    effect give @s minecraft:invisibility 10 0 true
    execute if entity @s[tag=rvn.p_phantom] run effect give @s minecraft:speed 10 1 true
    particle minecraft:large_smoke ~ ~1 ~ 0.3 0.7 0.3 0.02 30
    particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.7 0.3 0.02 12
    playsound minecraft:entity.phantom.flap player @a ~ ~ ~ 0.7 0.6
""")
wfn("shroud/unmeld", """
    # rvn:shroud/unmeld — fin du Fondu (temps écoulé, ou premier coup porté).
    tag @s remove rvn.melded
    scoreboard players set @s rvn.meld 0
    effect clear @s minecraft:invisibility
    execute if entity @s[tag=rvn.p_phantom] run effect clear @s minecraft:speed
    particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.7 0.3 0.04 10
""")
hook("tick/player", "\n".join([
    "execute if score @s rvn.meld matches 1.. run scoreboard players remove @s rvn.meld 1",
    "execute if entity @s[tag=rvn.melded] if score @s rvn.meld matches ..0 run function rvn:shroud/unmeld",
    "execute if entity @s[tag=rvn.melded] if score @s rvn.meld matches 1.. run particle minecraft:smoke ~ ~0.2 ~ 0.2 0.1 0.2 0.0 1 normal @a[distance=0.1..]",
]))
hook("load", "scoreboard objectives add rvn.meld dummy")

power("shroud/strike", {
    "type": "apoli:multiple", "hidden": True,
    # le coup sorti de l'ombre : +6 dégâts...
    "bonus": {"type": "apoli:modify_damage_dealt", "condition": MELDED,
              "modifier": {"operation": "addition", "amount": 6.0}},
    # ... puis on réapparaît.
    "reveal": {"type": "apoli:self_action_on_hit", "condition": MELDED,
               "entity_action": cmd(f"function {NS}:shroud/unmeld")},
    # le pas fantôme : pas de dégâts de chute pendant le Fondu
    "nofall": {"type": "apoli:invulnerability",
               "condition": {"type": "apoli:and", "conditions": [
                   MELDED, {"type": "apoli:has_command_tag", "command_tag": "rvn.p_phantom"}]},
               "damage_condition": {"type": "apoli:in_tag", "tag": "minecraft:is_fall"}},
    # la clé : une mise à mort pendant le Fondu le prolonge et soigne
    "wraith": {"type": "apoli:self_action_on_kill",
               "condition": {"type": "apoli:and", "conditions": [
                   MELDED, {"type": "apoli:has_command_tag", "command_tag": "rvn.p_wraith"}]},
               "entity_action": seq(cmd("scoreboard players add @s rvn.meld 60"),
                                    cmd("effect give @s minecraft:invisibility 10 0 true"),
                                    {"type": "apoli:heal", "amount": 4.0})},
})
power("shroud/unseen", {
    "type": "apoli:modify_damage_dealt", "hidden": True,
    "condition": {"type": "apoli:or", "conditions": [
        {"type": "apoli:sneaking"},
        {"type": "apoli:status_effect", "effect": "minecraft:invisibility"}]},
    "modifier": {"operation": "multiply_total", "amount": 0.3},
})
power("shroud/mark", {
    "type": "apoli:multiple", "hidden": True,
    "brand": {"type": "apoli:target_action_on_hit",
              "entity_action": {"type": "apoli:apply_effect", "effect": {
                  "effect": "minecraft:glowing", "duration": 160, "amplifier": 0, "show_particles": False}}},
    "prey": {"type": "apoli:modify_damage_dealt",
             "target_condition": {"type": "apoli:status_effect", "effect": "minecraft:glowing"},
             "modifier": {"operation": "multiply_total", "amount": 0.2}},
})
power("shroud/sever", {
    "type": "apoli:modify_damage_dealt", "hidden": True,
    "target_condition": {"type": "apoli:relative_health", "comparison": "<=", "compare_to": 0.3},
    "modifier": {"operation": "addition", "amount": 5.0},
})
