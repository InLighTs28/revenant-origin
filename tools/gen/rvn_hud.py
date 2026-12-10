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


def ov(tex, x, y, w, h, tw, th, u=0, v=0, rw=None, rh=None, cond=None, a=1.0):
    """Une image à l'écran, en pixel art 1:1. ATTENTION : region_width / region_height sont des ENTIERS
    fixes dans Apoli (pas d'expression) ; x, y, width, height, u, v acceptent des expressions."""
    e = {"texture": TEX + tex, "draw_mode": "texture", "draw_phase": "below_hud",
         "hide_with_hud": True, "visible_in_third_person": True, "anchor": "top_left",
         "x": x, "y": y, "width": w, "height": h, "u": u, "v": v,
         "region_width": rw if rw is not None else w, "region_height": rh if rh is not None else h,
         "texture_width": tw, "texture_height": th, "strength": a,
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


# --- l'animation : world_time compte les ticks du monde (20 par seconde), même en pause du cycle jour/nuit.
WT = "world_time"


def frame8(speed=3, off=0):
    """Numéro d'image 0..7 qui avance d'une image tous les « speed » ticks."""
    return f"(floor(({WT} + {off}) / {speed}) - 8 * floor(({WT} + {off}) / {8 * speed}))"


def frameN(n, speed, off=0):
    """Numéro d'image 0..n-1 qui avance d'une image tous les « speed » ticks."""
    return f"(floor(({WT} + {off}) / {speed}) - {n} * floor(({WT} + {off}) / {n * speed}))"


BREATH = f"(0.55 + 0.45 * sin({WT} * 0.07))"           # le halo des cadres respire (~4,5 s)
FP = 36                                                 # période du courant d'âme (rvn_hudart.py)
FLOW = f"(floor({WT} / 2) - {FP} * floor({WT} / {2 * FP}))"


def aura_of(tex, x, y, w, h, tw, th, **k):
    return ov(tex.replace(".png", "_aura.png"), x, y, w, h, tw, th, a=BREATH, **k)


def ready(k):
    """1 quand la case k est prête, 0 en recharge."""
    return f"(1 - min(1, resource(rvn:hud_c{k})))"


IN_REACH = {"type": "apoli:dimension", "dimension": f"{NS}:ashen_reach"}
NOT_REACH = dict(IN_REACH, inverted=True)

S = "resource(rvn:souls_bar)"
CAP = "max(1, resource(rvn:hud_cap))"
ANC = "resource(rvn:anchor)"
A1 = f"floor({FA} * min(1, {ANC} / 100))"
A2 = f"floor({FS} * min(1, {S} / {CAP}))"
overlays = [
    # --- la plaque au nom, puis les barres (remplissage entier, le « vide » posé sur la part manquante,
    #     le cadre par-dessus), tout ça passe SOUS le médaillon ---
    aura_of("plate.png", X0 + 28, Y0 + 2, 140, 25, 140, 25),
    ov("plate.png", X0 + 28, Y0 + 2, 140, 25, 140, 25),
    ov("numerals.png", X0 + 112, Y0 + 10, 12, 7, 72, 7, u="12 * resource(rvn:hud_emp)"),
    ov("fill_anchor.png", X0 + 38, Y0 + 23, FA, 6, FA + FP, 6, u=FLOW),
    ov("track_anchor.png", f"{X0 + 38} + {A1}", Y0 + 23, f"{FA} - {A1}", 6, 1, 6, rw=1, rh=6),
    aura_of("bar_anchor.png", X0 + 32, Y0 + 13, 136, 27, 136, 27),
    ov("bar_anchor.png", X0 + 32, Y0 + 13, 136, 27, 136, 27),
    ov("fill_souls.png", X0 + 41, Y0 + 35, FS, 3, FS + FP, 3, u=f"{FP} - {FLOW}"),
    ov("track_souls.png", f"{X0 + 41} + {A2}", Y0 + 35, f"{FS} - {A2}", 3, 1, 3, rw=1, rh=3),
    aura_of("bar_souls.png", X0 + 36, Y0 + 29, 118, 18, 118, 18),
    ov("bar_souls.png", X0 + 36, Y0 + 29, 118, 18, 118, 18),
    # --- les volutes d'âme, puis le médaillon : ombre cerclée de spectre, translucide quand on est une Ombre ---
    # les flammes d'âme : leur pied est caché sous les pointes du médaillon (calque posé AVANT lui)
    ov("flames.png", X0 - 10, Y0 - 26, 65, 89, 65 * 12, 89, u=f"65 * {frameN(12, 5)}"),
    aura_of("medallion.png", X0 - 10, Y0 - 10, 65, 65, 130, 65, cond=res("hud_ves", ">=", 1)),
    aura_of("medallion.png", X0 - 10, Y0 - 10, 65, 65, 130, 65, u=65, cond=res("hud_ves", "==", 0)),
    ov("medallion.png", X0 - 10, Y0 - 10, 65, 65, 130, 65, cond=res("hud_ves", ">=", 1)),
    ov("medallion.png", X0 - 10, Y0 - 10, 65, 65, 130, 65, u=65, cond=res("hud_ves", "==", 0)),
    # le cœur d'âme bat au centre
    ov("core.png", X0 + 18, Y0 + 18, 9, 9, 72, 9, u=f"9 * {frame8(3)}"),
]


# --- les quatre losanges : chacun une touche, un rôle, des états (voir rvn_hudart.py, section 7) ---
def icon(k, u, cond=None, a=None):
    cx, cy = SLOTS[k]
    return ov("icons.png", X0 + cx - 4, Y0 + cy - 4, 9, 9, 99, 9, u=u, cond=cond,
              a=a if a is not None else f"(0.4 + 0.6 * {ready(k)})")


for k, (cx, cy) in SLOTS.items():
    c = res(f"hud_c{k}", "==", 0)
    if k == 2:
        c = {"type": "apoli:and", "conditions": [c, res("hud_oath", ">=", 1)]}
    overlays.append(ov("slot_ring.png", X0 + cx - 8, Y0 + cy - 8, 17, 17, 136, 17, u=f"17 * {frame8(3, 7 * k)}",
                       cond=c, a=f"(0.75 + 0.25 * sin({WT} * 0.15 + {k}))"))
overlays += [
    icon(1, 0),                                                                    # FRAPPE : marteau
    icon(2, "9 * (1 + resource(rvn:hud_oath))",                                    # (le sceau reste terne)
         a=f"(0.4 + 0.6 * {ready(2)}) * (0.5 + 0.5 * min(1, resource(rvn:hud_oath)))"),                                   # SERMENT : sceau, ou l'icône du serment
    icon(3, 63, cond=NOT_REACH,                                                    # VOILE : œil (terne sans 5 âmes)
         a=f"(0.4 + 0.6 * {ready(3)}) * (0.45 + 0.55 * min(1, floor({'resource(rvn:souls_bar)'} / 5)))"),
    icon(3, 72, cond=IN_REACH),                                                    #         porte, dans les Confins
    icon(4, 81, cond=res("hud_echo", "==", 0)),                                    # LÉGION : crâne...
    icon(4, 90, cond=res("hud_echo", ">=", 1), a=f"(0.75 + 0.25 * sin({WT} * 0.5))"),  # ... qui appelle
]
cx, cy = SLOTS[4]
overlays += [
    ov("pips.png", X0 + cx - 8, Y0 + cy - 8, 17, 17, 85, 17, u="17 * resource(rvn:hud_leg)", cond=res("hud_leg", ">=", 1)),
    ov("call_ring.png", X0 + cx - 8, Y0 + cy - 8, 17, 17, 136, 17, u=f"17 * {frame8(2)}",
       cond=res("hud_echo", ">=", 1), a=f"(0.6 + 0.4 * sin({WT} * 0.5))"),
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

# --- les secondes restantes, écrites sur chaque case en recharge (sur une pastille sombre) ---
for k, (cx, cy) in SLOTS.items():
    on = res(f"hud_s{k}", ">=", 1)
    overlays.append(ov("cd_plate.png", X0 + cx - 5, Y0 + cy - 3, 11, 8, 11, 8, cond=on))
    for i, (p, c2) in enumerate(((10, res(f"hud_s{k}", ">=", 10)), (1, on))):
        d = f"floor(resource(rvn:hud_s{k}) / {p}) - 10 * floor(resource(rvn:hud_s{k}) / {p * 10})"
        # un seul chiffre : centré ; deux chiffres : côte à côte
        x = f"{X0 + cx - 2} + 2 * min(1, floor(resource(rvn:hud_s{k}) / 10))" if p == 1 else X0 + cx - 4
        overlays.append(ov("digits.png", x, Y0 + cy - 2, 4, 6, 44, 6, u=f"4 * ({d})", cond=c2))

# --- la rangée des minuteurs : une pastille par effet en cours, elles se serrent à gauche ---
# (Fondu, Coquille des soupirs, fenêtre de la Marée, recharge du Jugement, écho qui va s'effacer)
TIMERS = ["meld", "shell", "tide", "judg", "echo", "reform", "call", "forft"]
TY = Y0 + 54
for i, t in enumerate(TIMERS):
    before = " + ".join(f"min(1, resource(rvn:hud_t{u}))" for u in TIMERS[:i]) or "0"
    x = f"{X0 + 38} + 26 * ({before})"
    on = res(f"hud_t{t}", ">=", 1)
    overlays.append(aura_of("chip.png", x, TY, 24, 11, 24, 11, cond=on))
    overlays.append(ov("chip.png", x, TY, 24, 11, 24, 11, cond=on))
    overlays.append(ov("timers.png", f"{x} + 2", TY + 1, 9, 9, 72, 9, u=9 * i, cond=on))
    for j in range(3):
        p = 10 ** (2 - j)
        d = f"floor(resource(rvn:hud_t{t}) / {p}) - 10 * floor(resource(rvn:hud_t{t}) / {p * 10})"
        overlays.append(ov("digits.png", f"{x} + {11 + 4 * j}", TY + 3, 4, 6, 44, 6, u=f"4 * ({d})",
                           cond=res(f"hud_t{t}", ">=", p)))

hud = {"type": "apoli:multiple", "hidden": True, "draw": {"type": "apoli:overlay", "overlays": overlays}}
for k, mx in (("cap", 1000), ("emp", 5), ("ves", 4), ("asc", 999), ("oath", 5), ("echo", 1), ("leg", 4), ("s1", 99), ("s2", 99), ("s3", 99), ("s4", 99),
              ("tmeld", 999), ("tshell", 999), ("ttide", 999), ("tjudg", 999), ("techo", 999), ("treform", 999), ("tcall", 999), ("tforft", 999), ("c1", 100), ("c2", 100), ("c3", 100), ("c4", 100)):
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
# les losanges : quel serment, un écho à relever tout près, combien d'ombres levées
sync += ["scoreboard players set #o rvn.tmp 0"]
sync += [f"execute if entity @s[tag=rvn.c_{t}] run scoreboard players set #o rvn.tmp {i}"
         for i, t in enumerate(("iron", "shadow", "veil", "vigil", "shroud"), 1)]
sync += [f"apoli:resource operation @s {NS}:hud_oath = #o rvn.tmp",
         "execute store success score #o rvn.tmp if entity @e[type=minecraft:marker,tag=rvn.echo,distance=..6]",
         f"apoli:resource operation @s {NS}:hud_echo = #o rvn.tmp",
         "scoreboard players set #o rvn.tmp 0",
         "scoreboard players operation #me rvn.tmp = @s rvn.id",
         "execute as @e[tag=rvn.shadow] if score @s rvn.eown = #me rvn.tmp run scoreboard players add #o rvn.tmp 1",
         "execute if score #o rvn.tmp matches 5.. run scoreboard players set #o rvn.tmp 4",
         f"apoli:resource operation @s {NS}:hud_leg = #o rvn.tmp"]
# minuteurs, en secondes arrondies vers le haut : (ticks + 19) / 20
sync += ["scoreboard players set #20 rvn.tmp 20"]


def secs(src, dst):
    return [f"scoreboard players operation #o rvn.tmp = {src}",
            "execute if score #o rvn.tmp matches ..0 run scoreboard players set #o rvn.tmp -19",
            "scoreboard players add #o rvn.tmp 19",
            "scoreboard players operation #o rvn.tmp /= #20 rvn.tmp",
            f"apoli:resource operation @s {NS}:{dst} = #o rvn.tmp"]


for i in range(1, 5):
    sync += secs(f"@s rvn.cd{i}", f"hud_s{i}")
sync += secs("@s rvn.meld", "hud_tmeld") + secs("@s rvn.shellt", "hud_tshell") + secs("@s rvn.jcd", "hud_tjudg")
sync += ["scoreboard players set #t rvn.tmp 0",
         "execute if score @s rvn.tide matches 1.. run scoreboard players operation #t rvn.tmp = @s rvn.tidet"]
sync += secs("#t rvn.tmp", "hud_ttide")
sync += ["scoreboard players set #t rvn.tmp 0",
         "execute store result score #t rvn.tmp run scoreboard players get @e[type=minecraft:marker,tag=rvn.echo,distance=..6,sort=nearest,limit=1] rvn.et"]
sync += secs("#t rvn.tmp", "hud_techo")
sync += secs("@s rvn.reform", "hud_treform") + secs("@s rvn.callt", "hud_tcall") + secs("@s rvn.forft", "hud_tforft")
hook("hud/sync", "\n".join(sync))
hook("load", "\n".join(f"scoreboard objectives add rvn.cd{i} dummy\nscoreboard objectives add rvn.cm{i} dummy" for i in range(1, 5)))
