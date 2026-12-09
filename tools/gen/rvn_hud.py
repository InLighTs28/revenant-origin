# ===========================================================================
# 4 quinquies. Le HUD du Revenant (exécuté DANS rvn_build.py)
# ===========================================================================
# Pas de mod : le pouvoir apoli:overlay dessine des images du resource pack à l'écran.
# Ses champs (x, y, width, u...) acceptent des EXPRESSIONS qui lisent des ressources Apoli :
#   "width": "94 * min(1, resource(rvn:anchor) / 100)"  → une barre qui se remplit.
# Les scores restent la vérité ; rvn:hud/sync les recopie dans des ressources invisibles.
#
#   ┌──────┐┌───────────────────────────┐
#   │ IV   ││ Ancrage ▓▓▓▓▓▓▓▓▓▓░░░░░░  │   en haut à gauche
#   │ (âme)││ Âmes    ▓▓▓▓▓░░░░░░░░░░░  │
#   └──┬───┘└───────────────────────────┘
#      ▼    ▪▪▪▪  ◈ 123            ◆◆◆      enveloppe · âmes portées · Marée
#    [I][II][⟡][III]                        recharges des touches

TEX = f"{NS}:textures/gui/hud/"
X0, Y0 = 4, 4            # coin haut-gauche du HUD (pixels de l'interface)
BX, BY = X0 + 38, Y0 + 8  # cadre des barres
FW = 94                  # largeur utile d'une barre


def ov(tex, x, y, w, h, tw, th, u=0, v=0, rw=None, rh=None, cond=None, strength=1.0):
    e = {"texture": TEX + tex, "draw_mode": "texture", "draw_phase": "below_hud",
         "hide_with_hud": True, "visible_in_third_person": True, "anchor": "top_left",
         "x": x, "y": y, "width": w, "height": h, "u": u, "v": v,
         "region_width": rw if rw is not None else w, "region_height": rh if rh is not None else h,
         "texture_width": tw, "texture_height": th, "strength": strength,
         "red": 1.0, "green": 1.0, "blue": 1.0}
    if cond:
        e["condition"] = cond
    return e


def res(r, cmp, v):
    return {"type": "apoli:resource", "resource": f"{NS}:{r}", "comparison": cmp, "compare_to": v}


S = "resource(rvn:souls_bar)"
CAP = "max(1, resource(rvn:hud_cap))"
overlays = [
    # --- les barres (remplissages d'abord, le cadre par-dessus) ---
    ov("track.png", BX, BY, 116, 24, 116, 24),
    ov("fill_anchor.png", BX + 8, BY + 5, f"{FW} * min(1, resource(rvn:anchor) / 100)", 5, FW, 5,
       rw=f"{FW} * min(1, resource(rvn:anchor) / 100)"),
    ov("fill_souls.png", BX + 8, BY + 13, f"{FW} * min(1, {S} / {CAP})", 5, FW, 5,
       rw=f"{FW} * min(1, {S} / {CAP})"),
    ov("frame.png", BX, BY, 116, 24, 116, 24),
    # --- l'emblème : fer, ou spectre quand on est une Ombre ---
    ov("emblem.png", X0, Y0, 40, 48, 80, 48, cond=res("hud_ves", ">=", 1)),
    ov("emblem.png", X0, Y0, 40, 48, 80, 48, u=40, cond=res("hud_ves", "==", 0)),
    # le palier d'Emprise en chiffres romains (bande de 6 cases : ·, I, II, III, IV, V)
    ov("numerals.png", X0 + 12, Y0 + 16, 16, 10, 96, 10, u="16 * resource(rvn:hud_emp)"),
]
# --- l'Enveloppe : 4 plaques sous les barres ---
for i in range(4):
    overlays.append(ov("pip_iron.png", BX + 8 + i * 6, BY + 25, 5, 5, 10, 5,
                       u=f"5 * min(1, max(0, resource(rvn:hud_ves) - {i}))"))
# --- les âmes portées : icône + 3 chiffres ---
overlays.append(ov("soul.png", BX + 36, BY + 25, 5, 6, 5, 6))
DIG = [f"floor({S} / 100) - 10 * floor({S} / 1000)", f"floor({S} / 10) - 10 * floor({S} / 100)",
       f"{S} - 10 * floor({S} / 10)"]
for i, d in enumerate(DIG):
    overlays.append(ov("digits.png", BX + 43 + i * 5, BY + 25, 4, 6, 40, 6, u=f"4 * ({d})"))
# --- la Marée funèbre : 3 charges ---
for i in range(3):
    overlays.append(ov("pip_soul.png", BX + 92 + i * 7, BY + 25, 5, 5, 10, 5,
                       u=f"5 * min(1, max(0, resource(rvn:dark_tide_bar) - {i}))"))
# --- les recharges : 4 cases (I = active 1, II = active 2, voile = accroupi + active 2, III = active 3)
for i in range(4):
    cx = X0 + i * 16
    overlays.append(ov("cd.png", cx, Y0 + 50, 14, 14, 56, 14, u=14 * i))
    # un voile sombre qui descend à mesure que la recharge se termine
    overlays.append(ov("cd_mask.png", cx, Y0 + 50, 14, f"14 * resource(rvn:hud_c{i + 1}) / 100", 14, 14,
                       rh=f"14 * resource(rvn:hud_c{i + 1}) / 100", cond=res(f"hud_c{i + 1}", ">", 0)))

hud = {"type": "apoli:multiple", "hidden": True, "draw": {"type": "apoli:overlay", "overlays": overlays}}
for k, mx in (("cap", 1000), ("emp", 5), ("ves", 4), ("c1", 100), ("c2", 100), ("c3", 100), ("c4", 100)):
    hud[k] = {"type": "apoli:resource", "min": 0, "max": mx, "start_value": 0, "hud_render": {"should_render": False}}
power("hud", hud)

# Recharges : chaque pouvoir actif note sa recharge dans rvn.cd<n> (voir power() dans rvn_build.py).
wfn("hud/cd", """
    # rvn:hud/cd {s, t} — une touche vient de servir : la case s du HUD se voile pendant t ticks.
    $scoreboard players set @s rvn.cd$(s) $(t)
    $scoreboard players set @s rvn.cm$(s) $(t)
""")
hook("tick/player", "\n".join(
    f"execute if score @s rvn.cd{i} matches 1.. run scoreboard players remove @s rvn.cd{i} 1" for i in range(1, 5)))
sync = ["scoreboard players set #100 rvn.tmp 100",
        f"apoli:resource operation @s {NS}:hud_cap = @s rvn.cap",
        f"apoli:resource operation @s {NS}:hud_emp = @s rvn.emp",
        f"apoli:resource operation @s {NS}:hud_ves = @s rvn.vessel"]
for i in range(1, 5):
    sync += [f"scoreboard players operation #p rvn.tmp = @s rvn.cd{i}",
             "scoreboard players operation #p rvn.tmp *= #100 rvn.tmp",
             f"execute if score @s rvn.cm{i} matches 1.. run scoreboard players operation #p rvn.tmp /= @s rvn.cm{i}",
             f"apoli:resource operation @s {NS}:hud_c{i} = #p rvn.tmp"]
hook("hud/sync", "\n".join(sync))
hook("load", "\n".join(f"scoreboard objectives add rvn.cd{i} dummy\nscoreboard objectives add rvn.cm{i} dummy" for i in range(1, 5)))
