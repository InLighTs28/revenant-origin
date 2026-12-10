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
K = 4                    # les images sont peintes 4 fois plus fines que l'interface (voir rvn_hudart.py)
X0, Y0 = 4, 4            # coin haut-gauche du HUD (pixels de l'interface)
BX, BY = X0 + 32, Y0 + 9  # la double lame (passe sous l'emblème)
F1, F2 = 107, 93         # largeur utile des barres d'Ancrage et d'âmes
ROW = Y0 + 41            # rangée des pastilles
CDY = Y0 + 50            # rangée des recharges


def ov(tex, x, y, w, h, tw, th, u=0, v=0, rw=None, rh=None, cond=None, strength=1.0):
    """Une image à l'écran. w, h : taille à l'écran ; rw, rh : taille de la zone lue dans la texture
    (par défaut w*K, h*K : l'image haute définition est réduite). ATTENTION : region_width et
    region_height sont des ENTIERS fixes dans Apoli (pas d'expression) ; x, y, width, height, u, v
    acceptent des expressions."""
    e = {"texture": TEX + tex, "draw_mode": "texture", "draw_phase": "below_hud",
         "hide_with_hud": True, "visible_in_third_person": True, "anchor": "top_left",
         "x": x, "y": y, "width": w, "height": h, "u": u, "v": v,
         "region_width": rw if rw is not None else w * K, "region_height": rh if rh is not None else h * K,
         "texture_width": tw, "texture_height": th, "strength": strength,
         "red": 1.0, "green": 1.0, "blue": 1.0}
    if cond:
        e["condition"] = cond
    return e


def res(r, cmp, v):
    return {"type": "apoli:resource", "resource": f"{NS}:{r}", "comparison": cmp, "compare_to": v}


S = "resource(rvn:souls_bar)"
CAP = "max(1, resource(rvn:hud_cap))"
A1 = f"floor({F1} * min(1, resource(rvn:anchor) / 100))"
A2 = f"floor({F2} * min(1, {S} / {CAP}))"
overlays = [
    # --- les barres : remplissage entier, puis le « vide » posé par-dessus la part manquante
    #     (le vide est une bande uniforme : l'étirer ne déforme rien), puis le cadre ---
    ov("fill_anchor.png", BX + 6, BY + 6, F1, 8, F1 * K, 8 * K),
    ov("track_anchor.png", f"{BX + 6} + {A1}", BY + 6, f"{F1} - {A1}", 8, K, 8 * K, rw=K, rh=8 * K),
    ov("fill_souls.png", BX + 6, BY + 18, F2, 6, F2 * K, 6 * K),
    ov("track_souls.png", f"{BX + 6} + {A2}", BY + 18, f"{F2} - {A2}", 6, K, 6 * K, rw=K, rh=6 * K),
    ov("frame.png", BX, BY, 122, 30, 122 * K, 30 * K),
    # --- l'emblème : argent, ou spectre quand on est une Ombre ---
    ov("emblem.png", X0, Y0, 44, 57, 88 * K, 57 * K, cond=res("hud_ves", ">=", 1)),
    ov("emblem.png", X0, Y0, 44, 57, 88 * K, 57 * K, u=44 * K, cond=res("hud_ves", "==", 0)),
    # le palier d'Emprise en chiffres romains (bande de 6 cases : ◆, I, II, III, IV, V)
    ov("numerals.png", X0 + 11, Y0 + 15, 22, 16, 132 * K, 16 * K, u=f"{22 * K} * resource(rvn:hud_emp)"),
]
# --- l'Enveloppe : 4 plaques ---
for i in range(4):
    overlays.append(ov("pip_iron.png", X0 + 42 + i * 6, ROW, 5, 6, 10 * K, 6 * K,
                       u=f"{5 * K} * min(1, max(0, resource(rvn:hud_ves) - {i}))"))
# --- les âmes portées : flamme + 3 chiffres ---
overlays.append(ov("soul.png", X0 + 68, ROW, 6, 7, 6 * K, 7 * K))
DIG = [f"floor({S} / 100) - 10 * floor({S} / 1000)", f"floor({S} / 10) - 10 * floor({S} / 100)",
       f"{S} - 10 * floor({S} / 10)"]
for i, d in enumerate(DIG):
    overlays.append(ov("digits.png", X0 + 75 + i * 4, ROW, 4, 7, 40 * K, 7 * K, u=f"{4 * K} * ({d})"))
# --- la Marée funèbre : 3 charges ---
for i in range(3):
    overlays.append(ov("pip_soul.png", X0 + 92 + i * 7, ROW, 6, 6, 12 * K, 6 * K,
                       u=f"{6 * K} * min(1, max(0, resource(rvn:dark_tide_bar) - {i}))"))
# --- les recharges : 4 cases (I = active 1, II = active 2, voile = accroupi + active 2, III = active 3)
for i in range(4):
    cx = X0 + 42 + i * 16
    overlays.append(ov("cd.png", cx, CDY, 14, 14, 56 * K, 14 * K, u=14 * K * i))
    # un voile sombre sur l'intérieur de la case, qui descend à mesure que la recharge se termine
    overlays.append(ov("cd_mask.png", cx + 2, CDY + 2, 10, f"floor(10 * resource(rvn:hud_c{i + 1}) / 100)", K, K,
                       rw=K, rh=K, cond=res(f"hud_c{i + 1}", ">", 0)))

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
