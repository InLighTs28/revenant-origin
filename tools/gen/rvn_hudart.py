# Revenant — les images du HUD (exécuté DANS rvn_gui.py). Voir rvn_hud.py pour leur placement.
#
# Du VRAI pixel art : 1 pixel de texture = 1 pixel d'interface, comme le HUD vanilla.
# Règles suivies (celles des exemples de référence) :
#   - un contour sombre (prune presque noire, jamais du noir pur) autour de chaque forme ;
#   - une rampe courte de 4-5 teintes par matière ;
#   - la lumière vient d'en haut à gauche : arêtes claires en haut/à gauche, sombres en bas/à droite ;
#   - des reflets ponctuels (1 pixel) plutôt que des dégradés.
# Tout est dessiné par des fonctions déterministes : relancer le script redonne exactement les mêmes images.

HD = os.path.join(RP, "assets", "rvn", "textures", "gui", "hud")
os.makedirs(HD, exist_ok=True)
for _f in os.listdir(HD):
    os.remove(os.path.join(HD, _f))


def hx(s):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)


# Direction artistique : ESPRIT / FANTÔME / OMBRE. Les pièces sont des ombres solides (indigo presque
# noir) dont seules les arêtes tournées vers la lumière s'allument d'un liseré spectral ; un halo
# translucide flotte autour de chaque contour.
OUT = hx("05040a")                                                  # contour
PANEL = [hx("0a0812"), hx("120f1e"), hx("1a1629"), hx("241f38")]   # fonds (le vide)
METAL = [hx("0e0b1a"), hx("1c1832"), hx("2a2848"), hx("5fd0cc"), hx("dafffa")]  # ombre au liseré spectral
GHOST = [hx("0f3a44"), hx("16505e"), hx("1f6a76"), hx("9ff6ea"), hx("ffffff")]  # forme d'Ombre (sans armure)
SOULC = [hx("17424c"), hx("23787c"), hx("3fbfb4"), hx("7fe9da"), hx("d8fff6")]  # cyan d'âme
VIOL = [hx("2c1748"), hx("51298a"), hx("8052cc"), hx("b48cf0"), hx("eadcff")]   # violet des âmes
GOLD = [hx("2c1748"), hx("6a3aa8"), hx("a070e0"), hx("d6bcff"), hx("f6eeff")]   # lueur violette (Emprise)
BONE = [hx("2a4a58"), hx("7aa8b4"), hx("c8f0ee"), hx("f0fffd")]                # texte : pâleur de spectre
AURA = (95, 220, 210)


def aura(im):
    """Le halo spectral : les pixels vides qui touchent un contour prennent une lueur translucide."""
    W, H = im.size
    src = im.copy()
    for y in range(H):
        for x in range(W):
            if src.getpixel((x, y))[3]:
                continue
            n4 = sum(1 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                     if 0 <= x + dx < W and 0 <= y + dy < H and src.getpixel((x + dx, y + dy))[3] > 200)
            n8 = sum(1 for dx, dy in ((1, 1), (-1, 1), (1, -1), (-1, -1))
                     if 0 <= x + dx < W and 0 <= y + dy < H and src.getpixel((x + dx, y + dy))[3] > 200)
            if n4:
                im.putpixel((x, y), AURA + (120,))
            elif n8:
                im.putpixel((x, y), AURA + (55,))
    return im


def hsave(im, name, glow=False):
    """glow=True : le halo va dans un fichier à part, <nom>_aura.png, qui « respire » en jeu (rvn_hud.py)."""
    im.save(os.path.join(HD, name))
    if glow:
        a = aura(im.copy())
        only = canvas(*im.size)
        for y in range(im.height):
            for x in range(im.width):
                if not im.getpixel((x, y))[3]:
                    only.putpixel((x, y), a.getpixel((x, y)))
        only.save(os.path.join(HD, name.replace(".png", "_aura.png")))


def canvas(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def poly_mask(w, h, *polys, holes=()):
    m = Image.new("1", (w, h), 0)
    d = ImageDraw.Draw(m)
    for p in polys:
        d.polygon(p, fill=1)
    for p in holes:
        d.polygon(p, fill=0)
    return m


def inside(m, x, y):
    return 0 <= x < m.width and 0 <= y < m.height and m.getpixel((x, y))


def metal_shape(im, m, ramp, ox=0, oy=0, outline=True, spec=True):
    """Peint le masque m en métal : contour, arêtes éclairées en haut à gauche, ombrées en bas à droite."""
    W, H = m.size
    if outline:
        for y in range(H):
            for x in range(W):
                if not inside(m, x, y) and any(inside(m, x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    im.putpixel((x + ox, y + oy), OUT)
    for y in range(H):
        for x in range(W):
            if not inside(m, x, y):
                continue
            up, lf = inside(m, x, y - 1), inside(m, x - 1, y)
            dn, rt = inside(m, x, y + 1), inside(m, x + 1, y)
            up2, lf2 = inside(m, x, y - 2), inside(m, x - 1, y - 1)
            if not up or not lf:
                c = ramp[3]
            elif not dn or not rt:
                c = ramp[0]
            elif not up2 or not lf2:
                c = ramp[2]
            elif not inside(m, x + 1, y + 1) or not inside(m, x, y + 2):
                c = ramp[1]
            else:
                c = ramp[1] if (x + y) % 2 else ramp[2]
            im.putpixel((x + ox, y + oy), c)
    if spec:  # reflets : un pixel blanc au coin haut-gauche des arêtes éclairées
        for y in range(H):
            for x in range(W):
                if inside(m, x, y) and not inside(m, x, y - 1) and not inside(m, x - 1, y) and inside(m, x + 1, y) and inside(m, x, y + 1):
                    im.putpixel((x + ox, y + oy), ramp[4])


def field(im, m, ramp, ox=0, oy=0):
    """Un fond sombre en creux : plus sombre sous le rebord du haut."""
    for y in range(m.height):
        for x in range(m.width):
            if inside(m, x, y):
                c = ramp[0] if not inside(m, x, y - 1) or not inside(m, x - 1, y) else ramp[1] if not inside(m, x, y - 2) else ramp[2]
                im.putpixel((x + ox, y + oy), c)


def sprite(im, rows, pal, ox, oy, outline=True):
    """Pose un petit dessin décrit en caractères ; « k » ou le contour automatique = OUT."""
    pts = {}
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch not in " .":
                pts[(i, j)] = ch
    if outline:
        for (i, j) in list(pts):
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = (i + dx, j + dy)
                if q not in pts:
                    im.putpixel((ox + q[0], oy + q[1]), OUT)
    for (i, j), ch in pts.items():
        im.putpixel((ox + i, oy + j), OUT if ch == "k" else pal[ch])


# ------------------------------------------------------------ police pixel (lettres 4x5, chiffres 3x5)
FONT = {
    "R": ["###.", "#..#", "###.", "#.#.", "#..#"], "E": ["####", "#...", "###.", "#...", "####"],
    "V": ["#..#", "#..#", "#..#", ".##.", ".##."], "N": ["#..#", "##.#", "#.##", "#..#", "#..#"],
    "A": [".##.", "#..#", "####", "#..#", "#..#"], "T": ["###", ".#.", ".#.", ".#.", ".#."],
}
DIG = {
    "0": ["###", "#.#", "#.#", "#.#", "###"], "1": [".#.", "##.", ".#.", ".#.", "###"],
    "2": ["###", "..#", "###", "#..", "###"], "3": ["###", "..#", ".##", "..#", "###"],
    "4": ["#.#", "#.#", "###", "..#", "..#"], "5": ["###", "#..", "###", "..#", "###"],
    "6": ["###", "#..", "###", "#.#", "###"], "7": ["###", "..#", ".#.", ".#.", ".#."],
    "8": ["###", "#.#", "###", "#.#", "###"], "9": ["###", "#.#", "###", "..#", "###"],
    "/": ["..#", "..#", ".#.", "#..", "#.."],
}
ROMAN = {"I": ["#", "#", "#", "#", "#"], "V": ["#...#", "#...#", ".#.#.", ".#.#.", "..#.."]}


def text(im, s, x, y, top, bot, shadow=OUT, glyphs=None):
    """Texte pixel avec ombre portée d'1 px ; la ligne du haut un ton plus clair (comme les exemples)."""
    g = glyphs or {**FONT, **DIG, **ROMAN}
    cx = x
    for ch in s:
        rows = g[ch]
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                if c == "#":
                    im.putpixel((cx + i + 1, y + j + 1), shadow)
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                if c == "#":
                    im.putpixel((cx + i, y + j), top if j == 0 else bot)
        cx += len(rows[0]) + 1
    return cx


def text_w(s, glyphs=None):
    g = glyphs or {**FONT, **DIG, **ROMAN}
    return sum(len(g[c][0]) + 1 for c in s) - 1


# ------------------------------------------------------------ formes organiques (alpha.6)
# Rien ne doit être droit : épines qui se recourbent, cornes, coulures d'ectoplasme, bords déchirés.
# On AJOUTE ces formes autour des cadres (le creux où passe le remplissage ne bouge pas).
import math as _m


def bezier(p0, p1, p2, n=24):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (i / n for i in range(n + 1))]


def tendril(d, p0, p1, p2, w0):
    """Une corne / un filet qui s'effile : épais à la base, une pointe d'un pixel au bout."""
    pts = bezier(p0, p1, p2)
    for i in range(len(pts) - 1):
        w = max(1, round(w0 * (1 - i / len(pts))))
        d.line([pts[i], pts[i + 1]], fill=1, width=w)


def thorn(d, x, y, h, lean, up=True, w=3):
    """Une épine (triangle) posée sur un bord, penchée de « lean » pixels."""
    s = -1 if up else 1
    d.polygon([(x, y), (x + w, y), (x + w // 2 + lean, y + s * h)], fill=1)


def drip(d, x, y, h):
    """Une coulure d'ectoplasme sous un bord : une goutte qui pend."""
    d.line([(x, y), (x, y + h - 1)], fill=1, width=1)
    d.rectangle([x - 1, y, x + 1, y + 1], fill=1)
    d.rectangle([x - 1, y + h - 1, x, y + h], fill=1)


def grow(base_polys, w, h, extra, holes=()):
    """Masque = polygones de base + formes ajoutées par extra(draw), moins les creux."""
    m = Image.new("1", (w, h), 0)
    d = ImageDraw.Draw(m)
    for p in base_polys:
        d.polygon(p, fill=1)
    extra(d)
    for p in holes:
        d.polygon(p, fill=0)
    return m


def shift(poly, dx, dy):
    return [(x + dx, y + dy) for x, y in poly]


# ================================================================== 1. le médaillon (losange, 4 recharges)
MD = 45                       # le losange occupe 45 x 45
MC = 22                       # centre
SLOTS = {1: (22, 12), 2: (32, 22), 3: (22, 32), 4: (12, 22)}   # haut, droite, bas, gauche
SR = 8                        # demi-diagonale d'une case


def diamond(cx, cy, r):
    return [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]


ICONS = {
    1: ["hhhhhhb", "hbbbbbs", "sssssss", "..hbs..", "...b...", "...b...", "...s..."],   # marteau (coup)
    2: ["hhhhhhb", "hbbbbbs", "hbbsbbs", ".bbsbs.", ".bbbbs.", "..bbs..", "...s..."],   # écu (serment)
    3: ["..hhh..", ".h...b.", "h..c..s", "h.ccc.s", "b..c..s", ".b...s.", "..sss.."],   # œil (voile)
    4: [".hhhhh.", "hbbbbbb", "bk.b.kb", "bbbbbbs", ".bs.sb.", ".bbbbs.", ".s.s.s."],   # crâne (légion)
}


MP = 10                       # marge autour du losange pour les cornes et les épines (rvn_hud.py la connaît)
MW = MD + 2 * MP


def medallion(ramp, glow):
    big = canvas(MW, MW)
    C = MC + MP

    def flourish(d):
        # deux cornes qui jaillissent du haut et se recourbent vers l'extérieur
        tendril(d, (C - 6, C - 13), (C - 16, C - 18), (C - 13, C - 30), 4)
        tendril(d, (C + 6, C - 13), (C + 16, C - 18), (C + 13, C - 30), 4)
        # une épine haute au sommet, deux crocs sur les côtés, une queue qui pend en bas
        d.polygon([(C - 2, C - 20), (C + 2, C - 20), (C, C - 30)], fill=1)
        d.polygon([(C + 19, C - 2), (C + 19, C + 2), (C + 29, C - 3)], fill=1)
        d.polygon([(C - 19, C - 2), (C - 19, C + 2), (C - 29, C - 3)], fill=1)
        tendril(d, (C, C + 19), (C + 5, C + 25), (C - 2, C + 31), 3)
        # petites épines le long des arêtes basses, penchées comme des griffes
        for t in (0.35, 0.65):
            x = C + 21 * (1 - t); y = C + 21 * t
            d.polygon([(x - 1, y), (x + 2, y - 1), (x + 5, y + 3)], fill=1)
            d.polygon([(2 * C - x + 1, y), (2 * C - x - 2, y - 1), (2 * C - x - 5, y + 3)], fill=1)

    ring = grow([diamond(C, C, 21)], MW, MW, flourish, holes=[diamond(C, C, 17)])
    field(big, poly_mask(MW, MW, diamond(C, C, 17)), PANEL)
    metal_shape(big, ring, ramp)
    im = big
    MCo = MC
    for (x, y) in ((C, MP + 2), (C + 19, C), (C, C + 19), (MP + 2, C)):   # rivets aux quatre pointes
        im.putpixel((x, y), glow[3])
    for k, (cx, cy) in {k: (x + MP, y + MP) for k, (x, y) in SLOTS.items()}.items():   # les quatre cases : sertissage d'argent + creux + icône
        sm = poly_mask(MD, MD, diamond(cx, cy, SR), holes=[diamond(cx, cy, SR - 2)])
        metal_shape(im, sm, ramp, spec=False)
        field(im, poly_mask(MD, MD, diamond(cx, cy, SR - 2)), PANEL)
    # les icônes, la gemme du centre et les lueurs des cases sont des calques animés (voir plus bas)
    if ramp is GHOST:  # sans armure : la pièce devient translucide
        for y in range(MW):
            for x in range(MW):
                c = im.getpixel((x, y))
                if c[3] and c != OUT:
                    im.putpixel((x, y), c[:3] + (185,))
    return im


med = canvas(MW * 2, MW)
med.alpha_composite(medallion(METAL, SOULC), (0, 0))
med.alpha_composite(medallion(GHOST, SOULC), (MW, 0))
hsave(med, "medallion.png", glow=True)

# Voile de recharge sur une case : 15 images (0 = rien … 14 = case pleine), qui monte du bas.
CDN = 15
cdm = canvas(13 * CDN, 13)
for k in range(CDN):
    for y in range(13):
        for x in range(13):
            if abs(x - 6) + abs(y - 6) <= 6 and y >= 13 - k:
                cdm.putpixel((k * 13 + x, y), (10, 6, 16, 165))
hsave(cdm, "cd_mask.png")

# ================================================================== 2. la plaque au nom
# Une bannière d'ombre DÉCHIRÉE : bord du bas mangé, deux lambeaux qui flottent derrière, épines dessus.
PL, PT = 2, 5                                  # marges gauche / haut (rvn_hud.py les connaît)
PW, PH = 124 + PL + 14, 13 + PT + 7
plate = canvas(PW, PH)


def plate_extra(d):
    o = lambda x, y: (x + PL, y + PT)
    # lambeaux qui flottent après la pointe
    tendril(d, o(116, 3), o(126, 1), o(135, 4), 3)
    tendril(d, o(116, 9), o(124, 13), o(133, 16), 3)
    # épines sur le dessus, irrégulières
    for x, h, lean in ((40, 3, 2), (58, 5, 3), (71, 2, 1), (90, 4, 3), (104, 3, 2)):
        thorn(d, x + PL, 1 + PT, h, lean)


pm = grow([shift([(0, 1), (114, 1), (121, 6), (114, 11), (0, 11)], PL, PT)], PW, PH, plate_extra,
          holes=[shift(p, PL, PT) for p in ([(20, 12), (23, 9), (26, 12)], [(62, 12), (64, 10), (67, 12)],
                                             [(84, 12), (87, 10), (89, 12)])])
metal_shape(plate, pm, METAL)
field(plate, poly_mask(PW, PH, shift([(1, 3), (112, 3), (117, 6), (112, 9), (1, 9)], PL, PT)), PANEL)
sprite(plate, ["h.h.h", "hbhbh", "bbbbb", "sssss"], {"h": GOLD[4], "b": GOLD[3], "s": GOLD[1]}, 18 + PL, 4 + PT)
text(plate, "REVENANT", 27 + PL, 4 + PT, BONE[3], BONE[2])
hsave(plate, "plate.png", glow=True)

# chiffres romains d'Emprise : 6 cases de 12 x 7 (◆ I II III IV V), en or
NUMW = 12
num = canvas(NUMW * 6, 7)
for k, s in enumerate(["", "I", "II", "III", "IV", "V"]):
    if not s:
        sprite(num, [".h.", "hbs", ".s."], {"h": GOLD[4], "b": GOLD[3], "s": GOLD[1]}, k * NUMW + 5, 1, outline=False)
        continue
    text(num, s, k * NUMW + (NUMW - 1 - text_w(s)) // 2, 0, GOLD[4], GOLD[3])
hsave(num, "numerals.png")

# ================================================================== 3. la barre d'Ancrage (épaisse, chiffres dessus)
# rangées : contour 0 · métal 1-2 · contour 3 · REMPLISSAGE 4-9 · contour 10 · métal 11-12 · contour 13
AW, AH = 118, 14
FA = 108                                    # largeur utile du remplissage
AL, AT = 2, 6                                  # marges gauche / haut (rvn_hud.py les connaît)
AWX, AHX = AW + AL + 16, AH + AT + 7
fr = canvas(AWX, AHX)


def anchor_extra(d):
    o = lambda x, y: (x + AL, y + AT)
    # la pointe droite devient une griffe recourbée, et une seconde plus courte dessous
    tendril(d, o(112, 2), o(124, -1), o(131, 5), 4)
    tendril(d, o(108, 11), o(119, 14), o(126, 11), 3)
    # crête d'épines couchées vers l'arrière, de tailles inégales
    for x, h, lean in ((8, 2, 2), (19, 2, 3), (44, 2, 3), (55, 1, 2), (83, 2, 3), (103, 2, 2)):
        thorn(d, x + AL, 1 + AT, h, lean)
    # ectoplasme qui coule dessous
    for x, h in ((6, 3), (23, 2), (37, 3), (52, 2), (66, 3), (95, 2)):
        drip(d, x + AL, 12 + AT, h)


metal_shape(fr, grow([shift([(1, 1), (116, 1), (108, 12), (1, 12)], AL, AT)], AWX, AHX, anchor_extra,
                     holes=[shift([(3, 3), (112, 3), (107, 10), (3, 10)], AL, AT)]), METAL)
hsave(fr, "bar_anchor.png", glow=True)


FP = 36                                   # période du courant : la texture fait w + FP, le jeu la fait défiler


def fill_strip(w, h, ramp, dash):
    w += FP
    im = canvas(w, h)
    rows = {6: [4, 3, 2, 2, 1, 0], 3: [4, 3, 1]}[h]
    for y in range(h):
        for x in range(w):
            im.putpixel((x, y), ramp[rows[y]])
    # un courant d'âme : un reflet qui ondule, des bulles qui remontent (pas de motif régulier)
    T2 = 2 * _m.pi / FP
    for x in range(w):
        y = dash + round((h - 2) * 0.5 * (1 + _m.sin(x * T2) * _m.sin(x * 3 * T2 + 1)))
        if (x % FP) % 6 < 4:
            im.putpixel((x, min(h - 1, y)), ramp[4] if (x % FP) % 12 < 5 else ramp[3])
    for x in range(w):
        if (x % FP) in (5, 17, 26) and h > 3:
            im.putpixel((x, h - 2), ramp[3])
    return im


hsave(fill_strip(FA, 6, SOULC, 1), "fill_anchor.png")
tr = canvas(1, 6)
for y, c in enumerate([PANEL[0], PANEL[0], PANEL[1], PANEL[1], PANEL[2], PANEL[2]]):
    tr.putpixel((0, y), c)
hsave(tr, "track_anchor.png")

# chiffres 3x5 avec ombre : cases de 4 x 6 (0-9 puis « / »)
dg = canvas(4 * 11, 6)
for n, ch in enumerate("0123456789/"):
    text(dg, ch, n * 4, 0, BONE[3], BONE[2])
hsave(dg, "digits.png")

# ================================================================== 4. la barre des âmes (fine)
# rangées : contour 0 · métal 1 · contour 2 · REMPLISSAGE 3-5 · contour 6 · métal 7 · contour 8
SW, SH = 104, 9
FS = 96
SL, ST = 2, 3                                  # marges gauche / haut (rvn_hud.py les connaît)
SWX, SHX = SW + SL + 12, SH + ST + 6
fr2 = canvas(SWX, SHX)


def souls_extra(d):
    o = lambda x, y: (x + SL, y + ST)
    tendril(d, o(99, 2), o(108, 1), o(113, 6), 3)              # la queue qui se recourbe
    for x, h in ((10, 3), (29, 4), (47, 2), (61, 3), (90, 4)):
        drip(d, x + SL, 7 + ST, h)                              # des gouttes d'âme qui pendent
    for x, h, lean in ((70, 2, 2), (86, 2, 1)):
        thorn(d, x + SL, 1 + ST, h, lean, w=2)


metal_shape(fr2, grow([shift([(1, 1), (102, 1), (97, 7), (1, 7)], SL, ST)], SWX, SHX, souls_extra,
                      holes=[shift([(2, 2), (99, 2), (96, 6), (2, 6)], SL, ST)]), METAL)
hsave(fr2, "bar_souls.png", glow=True)
hsave(fill_strip(FS, 3, VIOL, 1), "fill_souls.png")
tr2 = canvas(1, 3)
for y, c in enumerate([PANEL[0], PANEL[1], PANEL[2]]):
    tr2.putpixel((0, y), c)
hsave(tr2, "track_souls.png")

# ================================================================== 5. les compteurs (icône 9x9 : âme, Marée, Enveloppe)
COUNTER_ICONS = [
    (["...h...", "..hb...", "..hbb..", ".hbcbs.", ".bcccs.", ".bbcbs.", "..sss.."],
     {"h": VIOL[4], "b": VIOL[3], "c": VIOL[2], "s": VIOL[1]}),
    (["...h...", "..hhb..", ".hbcbs.", "hbcccbs", ".bbcbs.", "..bss..", "...s..."],
     {"h": SOULC[4], "b": SOULC[3], "c": SOULC[2], "s": SOULC[1]}),
    (["hhhhhhb", "hbbbbbs", "hbcccbs", "hbbcbbs", ".bbcbs.", "..bbs..", "...s..."],
     {"h": METAL[4], "b": METAL[3], "c": SOULC[3], "s": METAL[1]}),
]
icons = canvas(9 * 3, 9)
for k, (rows, pal) in enumerate(COUNTER_ICONS):
    sprite(icons, rows, pal, k * 9 + 1, 1)
hsave(icons, "counters.png")

# ================================================================== 6. les volutes (au-dessus et sous le médaillon)
# Des filets d'âme qui montent de la pointe du losange, et une traîne de fantôme qui se défait en dessous.
import math as _m


def wisps(up, f=0):
    W, H = 22, 14
    im = canvas(W, H)
    for (cx, h, ph0, amp) in ((11, 14, 0.0, 1.6), (4, 8, 1.5, 1.2), (18, 10, 3.0, 1.2), (8, 5, 2.2, 0.6), (15, 6, 4.0, 0.6)):
        ph = ph0 + f * 2 * _m.pi / 8
        h = h - (f * 3 + cx) % 3                     # la flamme vacille
        for j in range(h):
            t = j / max(1, h - 1)
            x = int(round(cx + amp * _m.sin(j * 0.6 + ph)))
            y = (H - 1 - j) if up else j
            a = int(210 * (1 - t) + 40)
            c = SOULC[3] if t < 0.35 else SOULC[2] if t < 0.7 else SOULC[1]
            im.putpixel((x, y), c[:3] + (a,))
            if t < 0.3:  # plus épais près de la source
                im.putpixel((min(W - 1, x + 1), y), c[:3] + (a // 2,))
    for (x, y) in ((4, 2), (18, 1), (9, 0), (13, 3)):  # étincelles détachées, qui montent
        yy = (y + 7 - f) % 8
        im.putpixel((x, yy if up else H - 1 - yy), SOULC[4][:3] + (120,))
    return im


for _up, _n in ((True, "wisps_up.png"), (False, "wisps_down.png")):
    sheet = canvas(22 * 8, 14)
    for f in range(8):
        sheet.alpha_composite(wisps(_up, f), (22 * f, 0))
    hsave(sheet, _n)

# ================================================================== 7. calques animés du médaillon (alpha.7)
# Les quatre losanges ont chacun un rôle, une touche, et des états :
#   haut   · FRAPPE   (active 1)            : Écrasement. Marteau.
#   droite · SERMENT  (active 2, debout)    : la signature de ton serment ; sceau fermé si tu n'en as pas.
#   bas    · VOILE    (accroupi + active 2) : la Traversée ; œil dans le monde, porte dans les Confins.
#                                             Terne s'il te manque les 5 âmes du passage.
#   gauche · LÉGION   (active 3)            : Étreinte / Relève-toi ; crâne. Ses 4 pointes s'allument
#                                             une par ombre levée ; il appelle (violet) quand un écho est proche.
# Prête = l'icône est vive et une étincelle fait le tour de la case. En recharge = voile + icône terne.
IC = {
    "hammer": ICONS[1], "shield": ICONS[2], "eye": ICONS[3], "skull": ICONS[4],
    "sealed": ["..hhh..", ".h...b.", ".h...b.", "hbbbbbs", "hbbkbbs", "hbbkbbs", ".sssss."],
    "crown": ["h..h..h", "hb.b.bs", "hbbbbbs", "hbcbcbs", "hbbbbbs", "sssssss", "......."],
    "moon": ["..hhh..", ".hb..s.", "hb.....", "hb.....", "hb.....", ".bs..s.", "..sss.."],
    "lantern": ["..hhh..", "..b.s..", ".hbbbs.", ".bcccs.", ".bcccs.", ".hbbbs.", "..sss.."],
    "dagger": ["......h", ".....hb", "....hb.", "s..hb..", ".shb...", "..ss...", ".s..s.."],
    "door": [".hhhhh.", "hb...bs", "hb.c.bs", "hb.c.bs", "hb...bs", "hb...bs", "sssssss"],
    "skull_call": [".hhhhh.", "hbbbbbb", "bc.b.cb", "bbbbbbs", ".bs.sb.", ".bbbbs.", ".s.s.s."],
}
ICON_ORDER = ["hammer", "sealed", "shield", "crown", "moon", "lantern", "dagger", "eye", "door", "skull", "skull_call"]
ics = canvas(9 * len(ICON_ORDER), 9)
for i, k in enumerate(ICON_ORDER):
    pal = {"h": BONE[3], "b": BONE[2], "s": BONE[1], "c": (VIOL if k == "skull_call" else SOULC)[3]}
    sprite(ics, IC[k], pal, i * 9 + 1, 1)
hsave(ics, "icons.png")

# étincelle qui fait le tour d'une case (17 x 17, 8 images) — cyan quand prête, violet pour l'appel de la Légion
_per = sorted([(x, y) for y in range(17) for x in range(17) if abs(x - 8) + abs(y - 8) == 7],
              key=lambda p: _m.atan2(p[1] - 8, p[0] - 8))


def ring(ramp, f):
    """La case prête : son sertissage s'allume, et deux étincelles blanches en font le tour."""
    im = canvas(17, 17)
    for y in range(17):                          # le creux s'éclaire un peu
        for x in range(17):
            if abs(x - 8) + abs(y - 8) < 6:
                im.putpixel((x, y), ramp[2][:3] + (70,))
    for (x, y) in _per:
        im.putpixel((x, y), ramp[4][:3] + (190,))
    n = len(_per)
    for h0 in (0, n // 2):                     # deux étincelles opposées qui tournent
        head = (f * n) // 8 + h0
        for k in range(4):
            x, y = _per[(head - k) % n]
            im.putpixel((x, y), (255, 255, 255, 255 - k * 30))
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):   # l'étincelle déborde d'un pixel
                if k == 0 and 0 <= x + dx < 17 and 0 <= y + dy < 17 and not im.getpixel((x + dx, y + dy))[3] > 200:
                    im.putpixel((x + dx, y + dy), ramp[4][:3] + (160,))
    return im


for _ramp, _n in ((SOULC, "slot_ring.png"), (VIOL, "call_ring.png")):
    sheet = canvas(17 * 8, 17)
    for f in range(8):
        sheet.alpha_composite(ring(_ramp, f), (17 * f, 0))
    hsave(sheet, _n)

# les pointes de la case Légion : 0 à 4 ombres levées
pips = canvas(17 * 5, 17)
for n in range(5):
    for i, (x, y) in enumerate(((8, 1), (15, 8), (8, 15), (1, 8))):
        if i < n:
            sprite(pips, [".h.", "hcs", ".s."], {"h": VIOL[4], "c": VIOL[3], "s": VIOL[2]}, n * 17 + x - 1, y - 1, outline=False)
hsave(pips, "pips.png")

# la gemme du centre : un cœur d'âme qui bat (9 x 9, 8 images)
core = canvas(9 * 8, 9)
for f, r in enumerate((2, 3, 4, 3, 3, 2, 2, 2)):
    for y in range(9):
        for x in range(9):
            dd = abs(x - 4) + abs(y - 4)
            if dd <= r:
                c = SOULC[4] if dd == 0 else SOULC[3] if dd < r - 1 else SOULC[2] if dd < r else SOULC[1]
                core.putpixel((f * 9 + x, y), c)
            elif dd == r + 1:
                core.putpixel((f * 9 + x, y), OUT)
hsave(core, "core.png")

# ================================================================== 8. flammes d'âme attachées au médaillon (alpha.8)
# Les flammes naissent SUR les pointes : leur pied est caché derrière la pointe (le calque passe sous le
# médaillon), seul le haut ondule, et l'ondulation grandit avec la hauteur. 12 images, lentes (rvn_hud.py).
# Sous la queue, une goutte d'ectoplasme se forme, se détache et tombe.
FLN = 12                                   # images
FLW, FLH, FLY = MW, MW + 24, 16            # calque : 65 x 89 ; le médaillon commence à y = 16
_C = MC + MP
FLAMES = [  # (x, y du bout de la pointe, hauteur, largeur, décalage de phase, penché)
    (_C, 2, 13, 3, 0.0, 0.0),
    (_C - 13, 2, 9, 2, 2.1, -0.6),
    (_C + 13, 2, 9, 2, 4.2, 0.6),
    (3, _C - 3, 6, 1, 1.0, -0.4),
    (MW - 4, _C - 3, 6, 1, 3.3, 0.4),
]


def flame(im, bx, by, h, w, ph, lean, f):
    t = 2 * _m.pi * f / FLN
    hh = h + 1.3 * _m.sin(t + ph) + 0.7 * _m.sin(2 * t + ph * 1.7)   # la flamme respire, sans à-coups
    hh = max(3, int(round(hh)))
    base = by + 2                                  # 2 px sous le bout : le pied se cache dans la pointe
    for j in range(hh + 2):
        k = j / hh                                 # 0 au pied, 1 au sommet
        sway = (1.6 * _m.sin(t * 1.0 + ph - j * 0.45) * k ** 1.3) + lean * j * 0.35
        half = w * (1 - k) ** 0.7 + (0.6 if k < 0.5 else 0)
        y = base - j
        for i in range(-3, 4):
            x = bx + i
            dxv = abs(i - sway)
            if j > hh:
                continue
            if dxv <= half:
                core = dxv <= half * 0.4
                if k < 0.35:
                    c = SOULC[4] if core else SOULC[3]
                elif k < 0.7:
                    c = SOULC[3] if core else SOULC[2]
                else:
                    c = SOULC[2] if core else SOULC[1]
                a = int(255 * (1 - max(0, k - 0.55) * 1.6)) if k > 0.55 else 255
                if 0 <= x < FLW and 0 <= y < FLH and a > 30:
                    im.putpixel((x, y), c[:3] + (a,))
            elif dxv <= half + 1 and k < 0.8:     # un liseré translucide autour
                if 0 <= x < FLW and 0 <= y < FLH and not im.getpixel((x, y))[3]:
                    im.putpixel((x, y), AURA + (70,))
    # une braise qui se détache du sommet et monte lentement en s'éteignant
    rise = (f + int(ph * 2)) % FLN
    ey = base - hh - 1 - rise // 2
    ex = bx + int(round(1.5 * _m.sin(t + ph + rise * 0.5) + lean * 3))
    a = int(220 * (1 - rise / FLN))
    if 0 <= ex < FLW and 0 <= ey < FLH and a > 20:
        im.putpixel((ex, ey), SOULC[4][:3] + (a,))


def drip_frame(im, bx, by, f):
    """Une goutte qui gonfle au bout de la queue (images 0-6), se détache et tombe en pâlissant (7-11)."""
    if f < 7:
        r = f / 6
        for j in range(1 + int(r * 2)):
            im.putpixel((bx, by + 1 + j), SOULC[2][:3] + (230,))
        if f >= 4:
            im.putpixel((bx - 1, by + 2 + int(r * 2)), SOULC[1][:3] + (200,))
            im.putpixel((bx, by + 2 + int(r * 2)), SOULC[3][:3] + (240,))
    else:
        k = f - 7
        y = by + 4 + k * k                        # elle accélère en tombant
        a = 230 - k * 40
        if y + 1 < FLH:
            im.putpixel((bx, y), SOULC[3][:3] + (a,))
            im.putpixel((bx, y + 1), SOULC[2][:3] + (a // 2,))


fl = canvas(FLW * FLN, FLH)
for f in range(FLN):
    fr_ = canvas(FLW, FLH)
    for (bx, by, h, w, ph, lean) in FLAMES:
        flame(fr_, bx, by + FLY, h, w, ph, lean, f)
    drip_frame(fr_, _C - 2, _C + 31 + FLY, f)
    fl.alpha_composite(fr_, (FLW * f, 0))
hsave(fl, "flames.png")

# ================================================================== 9. minuteurs (alpha.9)
# Une pastille sombre sous les secondes restantes d'une case en recharge (11 x 8).
cdp = canvas(11, 8)
metal_shape(cdp, poly_mask(11, 8, [(1, 0), (9, 0), (10, 1), (10, 6), (9, 7), (1, 7), (0, 6), (0, 1)]), PANEL, spec=False)
hsave(cdp, "cd_plate.png")
# Icônes des effets en cours (9 x 9) : Fondu, Coquille, Marée, Jugement, écho qui s'efface
TIMER_ICONS = [
    ([".hhhhh.", "hb...bs", "b.c.c.s", "b.....s", "hb...bs", ".bbbbs.", "..sss.."], SOULC),   # Fondu (capuche vide)
    ([".hhhhh.", "hb...bs", "h.....s", "h..c..s", "b.....s", ".b...s.", "..sss.."], METAL),   # Coquille
    (["...h...", "..hb...", ".hbcb..", "hbcccbs", ".bbcbs.", "..bss..", "...s..."], SOULC),   # Marée
    (["...h...", "...h...", "...b...", "...b...", "hbbbbbs", "...b...", "...s..."], GOLD),    # Jugement (recharge)
    (["..h....", ".hb.h..", "..bhb..", ".hbcb..", "hbcccb.", ".bcccs.", "..sss.."], VIOL),    # écho qui s'efface
    (["h.h.h.h", ".hbcb..", "..hcb..", ".hbcbs.", "hbcccbs", ".bbcbs.", "..sss.."], GHOST),   # reformation (forme qui se rassemble)
    (["..h.h..", ".h.c.b.", "h.ccc.s", "..ccc..", "hbbbbbs", "hbsbsbs", ".sssss."], SOULC),   # un appel (feu des âmes)
    (["h.....h", ".h...b.", "..hcb..", "...c...", "..bcs..", ".b...s.", "s.....s"], [hx("3a0a12"), hx("6a1020"), hx("b0203a"), hx("e05060"), hx("ffc0c8")]),  # une âme due
]
tic = canvas(9 * len(TIMER_ICONS), 9)
for i, (rows, r) in enumerate(TIMER_ICONS):
    sprite(tic, rows, {"h": r[4], "b": r[3], "c": r[2], "s": r[1]}, i * 9 + 1, 1)
hsave(tic, "timers.png")
# Le fond d'une pastille de minuteur (24 x 11)
chip = canvas(24, 11)
metal_shape(chip, poly_mask(24, 11, [(4, 0), (22, 0), (23, 1), (23, 9), (22, 10), (4, 10), (0, 5)]), PANEL, spec=False)
hsave(chip, "chip.png", glow=True)
