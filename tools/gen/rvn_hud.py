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
X0, Y0 = 14, 22          # coin haut-gauche du médaillon (pixels de l'interface ; les volutes montent au-dessus)
FA, FS = 108, 96         # largeur utile des barres d'Ancrage et d'âmes
SLOTS = {1: (22, 12), 2: (32, 22), 3: (22, 32), 4: (12, 22)}   # cases du médaillon (voir rvn_hudart.py)


def ov(tex, x, y, w, h, tw, th, u=0, v=0, rw=None, rh=None, cond=None):
    """Une image à l'écran, en pixel art 1:1. ATTENTION : region_width / region_height sont des ENTIERS
    fixes dans Apoli (pas d'expression) ; x, y, width, height, u, v acceptent des expressions."""
    e = {"texture": TEX + tex, "draw_mode": "texture", "draw_phase": "below_hud",
         "hide_with_hud": True, "visible_in_third_person": True, "anchor": "top_left",
         "x": x, "y": y, "width": w, "height": h, "u": u, "v": v,
         "region_width": rw if rw is not None else w, "region_height": rh if rh is not None else h,
         "texture_width": tw, "texture_height": th, "strength": 1.0,
         "red": 1.0, "green": 1.0, "blue": 1.0}
    if cond:
        e["condition"] = cond
    return e


def res(r, cmp, v):
    return {"type": "apoli:resource", "resource": f"{NS}:{r}", "comparison": cmp, "compare_to": v}


def digits(x, y, val, res_id, n=3, hide_zero=False):
    """n chiffres alignés à droite, sans zéros inutiles devant (chaque chiffre a sa condition)."""
    out = []
    for i in range(n):
        p = 10 ** (n - 1 - i)
        d = f"floor({val} / {p}) - 10 * floor({val} / {p * 10})"
        cond = res(res_id, ">=", p) if (p > 1 or hide_zero) else None
        out.append(ov("digits.png", x + i * 4, y, 4, 6, 44, 6, u=f"4 * ({d})", cond=cond))
    return out


S = "resource(rvn:souls_bar)"
CAP = "max(1, resource(rvn:hud_cap))"
ANC = "resource(rvn:anchor)"
A1 = f"floor({FA} * min(1, {ANC} / 100))"
A2 = f"floor({FS} * min(1, {S} / {CAP}))"
overlays = [
    # --- la plaque au nom, puis les barres (remplissage entier, le « vide » posé sur la part manquante,
    #     le cadre par-dessus), tout ça passe SOUS le médaillon ---
    ov("plate.png", X0 + 28, Y0 + 2, 140, 25, 140, 25),
    ov("numerals.png", X0 + 112, Y0 + 10, 12, 7, 72, 7, u="12 * resource(rvn:hud_emp)"),
    ov("fill_anchor.png", X0 + 38, Y0 + 23, FA, 6, FA, 6),
    ov("track_anchor.png", f"{X0 + 38} + {A1}", Y0 + 23, f"{FA} - {A1}", 6, 1, 6, rw=1, rh=6),
    ov("bar_anchor.png", X0 + 32, Y0 + 13, 136, 27, 136, 27),
    ov("fill_souls.png", X0 + 41, Y0 + 35, FS, 3, FS, 3),
    ov("track_souls.png", f"{X0 + 41} + {A2}", Y0 + 35, f"{FS} - {A2}", 3, 1, 3, rw=1, rh=3),
    ov("bar_souls.png", X0 + 36, Y0 + 29, 118, 18, 118, 18),
    # --- les volutes d'âme, puis le médaillon : ombre cerclée de spectre, translucide quand on est une Ombre ---
    ov("wisps_up.png", X0 + 12, Y0 - 22, 22, 14, 22, 14),
    ov("wisps_down.png", X0 + 12, Y0 + 52, 22, 14, 22, 14),
    ov("medallion.png", X0 - 10, Y0 - 10, 65, 65, 130, 65, cond=res("hud_ves", ">=", 1)),
    ov("medallion.png", X0 - 10, Y0 - 10, 65, 65, 130, 65, u=65, cond=res("hud_ves", "==", 0)),
]
# l'Ancrage écrit sur sa barre : « 72/100 »
overlays += digits(X0 + 80, Y0 + 23, ANC, "anchor")
overlays.append(ov("digits.png", X0 + 92, Y0 + 23, 4, 6, 44, 6, u=40))
overlays += [ov("digits.png", X0 + 96 + i * 4, Y0 + 23, 4, 6, 44, 6, u=4 * d) for i, d in enumerate((1, 0, 0))]
# l'Ascension (rang sans fin, après l'Emprise V) : « · 12 » après le chiffre romain
overlays += digits(X0 + 126, Y0 + 10, "resource(rvn:hud_asc)", "hud_asc", hide_zero=True)
# --- les recharges : un voile qui monte du bas de chaque case du médaillon ---
for k, (cx, cy) in SLOTS.items():
    overlays.append(ov("cd_mask.png", X0 + cx - 6, Y0 + cy - 6, 13, 13, 195, 13,
                       u=f"13 * min(14, floor((14 * resource(rvn:hud_c{k}) + 99) / 100))",
                       cond=res(f"hud_c{k}", ">", 0)))
# --- les compteurs : âmes portées, charges de Marée, plaques de l'Enveloppe ---
CY = Y0 + 42
overlays.append(ov("counters.png", X0 + 38, CY, 9, 9, 27, 9, u=0))
overlays += digits(X0 + 48, CY + 2, S, "souls_bar")
overlays.append(ov("counters.png", X0 + 64, CY, 9, 9, 27, 9, u=9))
overlays += digits(X0 + 74, CY + 2, "resource(rvn:dark_tide_bar)", "dark_tide_bar", n=1)
overlays.append(ov("counters.png", X0 + 82, CY, 9, 9, 27, 9, u=18))
overlays += digits(X0 + 92, CY + 2, "resource(rvn:hud_ves)", "hud_ves", n=1)

hud = {"type": "apoli:multiple", "hidden": True, "draw": {"type": "apoli:overlay", "overlays": overlays}}
for k, mx in (("cap", 1000), ("emp", 5), ("ves", 4), ("asc", 999), ("c1", 100), ("c2", 100), ("c3", 100), ("c4", 100)):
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
        f"apoli:resource operation @s {NS}:hud_ves = @s rvn.vessel",
        f"apoli:resource operation @s {NS}:hud_asc = @s rvn.asc"]
for i in range(1, 5):
    sync += [f"scoreboard players operation #p rvn.tmp = @s rvn.cd{i}",
             "scoreboard players operation #p rvn.tmp *= #100 rvn.tmp",
             f"execute if score @s rvn.cm{i} matches 1.. run scoreboard players operation #p rvn.tmp /= @s rvn.cm{i}",
             f"apoli:resource operation @s {NS}:hud_c{i} = #p rvn.tmp"]
hook("hud/sync", "\n".join(sync))
hook("load", "\n".join(f"scoreboard objectives add rvn.cd{i} dummy\nscoreboard objectives add rvn.cm{i} dummy" for i in range(1, 5)))
