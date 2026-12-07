# Revenant — le cadre de l'écran d'origine, version 2 (exécuté DANS rvn_gui.py).
# Fond, cadre, plaque du nom, barre de défilement. Formes : griffes aux coins, cimier à cornes,
# fermoir-crâne, plaques de fer martelé fendues de veines d'âme, sol de cendre craquelé.
import math

W, H = 176, 182
BAND = 9  # épaisseur du cadre d'Origins : le texte commence juste après


def h(x, y, s=0):
    """Bruit déterministe 0..1 (pas de module externe)."""
    n = (x * 374761393 + y * 668265263 + s * 2147483647) & 0xFFFFFFFF
    n = (n ^ (n >> 13)) * 1274126177 & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535


def smooth(x, y, scale, s=0):
    """Bruit de valeur lissé (pour le métal martelé et la brume)."""
    gx, gy = x / scale, y / scale
    x0, y0 = int(gx), int(gy)
    fx, fy = gx - x0, gy - y0
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = h(x0, y0, s), h(x0 + 1, y0, s)
    c, d = h(x0, y0 + 1, s), h(x0 + 1, y0 + 1, s)
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def walk(img, x, y, n, col, core=None, mask=None, seed=0, wobble=0.35, ang=None):
    """Une fissure : marche aléatoire. mask(x, y) dit où l'on a le droit de dessiner."""
    r = random.Random(seed)
    a = ang if ang is not None else r.random() * 2 * math.pi
    for i in range(n):
        a += (r.random() - 0.5) * wobble * 2
        x += math.cos(a)
        y += math.sin(a)
        ix, iy = int(round(x)), int(round(y))
        if not (0 <= ix < img.width and 0 <= iy < img.height):
            break
        if mask and not mask(ix, iy):
            break
        img.putpixel((ix, iy), core if (core and i % 5 in (1, 2)) else col)


# ============================================================ fond : sol de cendre craquelé
bg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
for y in range(H):
    for x in range(W):
        # vignette : plus sombre vers les bords, un peu de brume d'âme au centre bas
        dx, dy = (x - W / 2) / (W / 2), (y - H * 0.55) / (H / 2)
        v = min(1, dx * dx * 0.6 + dy * dy * 0.7)
        c = mix(ASH1, VOID, v * 0.8)
        fog = smooth(x, y, 22, 3) * smooth(x, y, 9, 4)
        if fog > 0.42:
            c = mix(c, SOUL0, min(0.28, (fog - 0.42) * 0.9) * (1 - v))
        if h(x, y, 9) < 0.02:
            c = mix(c, ASH2, 0.9)
        bg.putpixel((x, y), c)
inside = lambda x, y: BAND <= x < W - BAND and BAND <= y < H - BAND
for k in range(16):
    r = random.Random(100 + k)
    walk(bg, r.randrange(W), r.randrange(H), r.randrange(15, 45), mix(VOID, ASH0, 0.3),
         core=mix(SOUL0, ASH1, 0.5) if k % 4 == 0 else None, mask=inside, seed=200 + k)
# Le cercle de l'Autel, gravé et très effacé.
cx, cy = W // 2, H // 2 + 12
for r_, a_ in ((60, 0.25), (54, 0.14), (30, 0.10)):
    for i in range(900):
        an = i / 900 * 2 * math.pi
        x, y = int(cx + r_ * math.cos(an)), int(cy + r_ * math.sin(an))
        if inside(x, y):
            bg.putpixel((x, y), mix(bg.getpixel((x, y)), SOUL0, a_))
for k in range(8):
    an = k / 8 * 2 * math.pi + math.pi / 8
    for rr in range(30, 61):
        x, y = int(cx + rr * math.cos(an)), int(cy + rr * math.sin(an))
        if inside(x, y) and rr % 3:
            bg.putpixel((x, y), mix(bg.getpixel((x, y)), SOUL0, 0.16))
save(bg, "background.png")

# ============================================================ cadre : fer martelé, griffes, cimier
bd = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dr = ImageDraw.Draw(bd)


def in_band(x, y):
    return x < BAND or y < BAND or x >= W - BAND or y >= H - BAND


# 1) les plaques
for y in range(H):
    for x in range(W):
        if not in_band(x, y):
            continue
        n = smooth(x, y, 5, 1) * 0.7 + h(x, y, 2) * 0.3
        c = mix(IRON0, IRON1, n)
        # joints entre plaques, tous les 30 px environ
        along = x if (y < BAND or y >= H - BAND) else y
        if along % 30 == 0:
            c = VOID
        elif along % 30 == 1:
            c = mix(c, IRON2, 0.5)
        bd.putpixel((x, y), c)
# 2) biseaux : contour noir, arête claire dehors, ombre dedans, fil d'âme
for y in range(H):
    for x in range(W):
        if not in_band(x, y):
            continue
        d_out = min(x, y, W - 1 - x, H - 1 - y)
        d_in = min(abs(x - (BAND - 1)) if x < BAND else 99, abs(y - (BAND - 1)) if y < BAND else 99,
                   abs(x - (W - BAND)) if x >= W - BAND else 99, abs(y - (H - BAND)) if y >= H - BAND else 99)
        if d_out == 0:
            bd.putpixel((x, y), VOID)
        elif d_out == 1:
            bd.putpixel((x, y), IRON3 if (x < W / 2 and y < H / 2) or (y < 2) else IRON2)
        elif d_in == 0 and inside(x + (1 if x < BAND else -1 if x >= W - BAND else 0),
                                  y + (1 if y < BAND else -1 if y >= H - BAND else 0)):
            bd.putpixel((x, y), VOID)
        elif d_in == 1:
            bd.putpixel((x, y), IRON0)
# fil d'âme juste à l'intérieur (pixels à demi transparents : il luit sur le fond)
for x in range(BAND, W - BAND):
    bd.putpixel((x, BAND), SOUL1[:3] + (110,))
    bd.putpixel((x, H - BAND - 1), SOUL1[:3] + (110,))
for y in range(BAND, H - BAND):
    bd.putpixel((BAND, y), SOUL1[:3] + (110,))
    bd.putpixel((W - BAND - 1, y), SOUL1[:3] + (110,))
# 3) veines d'âme dans le métal
band_mask = lambda x, y: in_band(x, y) and 2 <= min(x, y, W - 1 - x, H - 1 - y) <= BAND - 3
for k in range(14):
    r = random.Random(300 + k)
    side = k % 4
    pos = r.randrange(20, (W if side < 2 else H) - 20)
    sx, sy = [(pos, 4), (pos, H - 5), (4, pos), (W - 5, pos)][side]
    an = 0 if side < 2 else math.pi / 2
    walk(bd, sx, sy, r.randrange(8, 20), SOUL1, core=SOUL3, mask=band_mask, seed=400 + k, wobble=0.5,
         ang=an + (math.pi if r.random() < 0.5 else 0))
# 4) rivets
def rivet(x, y, glow=False):
    for dx, dy, c in ((0, 0, SOUL3 if glow else IRON2), (-1, 0, IRON3), (0, -1, IRON3),
                      (1, 0, IRON0), (0, 1, IRON0), (1, 1, VOID)):
        bd.putpixel((x + dx, y + dy), c)


for x in range(15, W - 10, 30):
    rivet(x, 4); rivet(x, H - 5)
for y in range(15, H - 10, 30):
    rivet(4, y); rivet(W - 5, y)


# 5) griffes aux coins : trois serres de fer qui mordent sur le cadre, gemme d'âme au centre
def claw(cx_, cy_, sx, sy):
    P = lambda px, py: (cx_ + sx * px, cy_ + sy * py)
    # la plaque d'angle, en biseau
    dr.polygon([P(0, 0), P(30, 0), P(20, 5), P(12, 12), P(5, 20), P(0, 30)], fill=IRON2, outline=VOID)
    dr.line([P(2, 2), P(26, 2)], fill=IRON3)
    dr.line([P(2, 2), P(2, 26)], fill=IRON3)
    # trois serres qui mordent vers l'intérieur, de plus en plus longues vers le coin
    for t, ln in ((16, 4), (11, 6), (BAND + 1, 9)):
        dr.polygon([P(t, BAND - 2), P(t + 4, BAND - 2), P(t + 1, BAND - 2 + ln)], fill=IRON3, outline=VOID)
        dr.polygon([P(BAND - 2, t), P(BAND - 2, t + 4), P(BAND - 2 + ln, t + 1)], fill=IRON3, outline=VOID)
    # la gemme d'âme
    gx, gy = P(6, 6)
    for dx, dy, c in ((0, 0, SOUL3), (1, 0, SOUL2), (-1, 0, SOUL2), (0, 1, SOUL2), (0, -1, SOUL2),
                      (1, 1, SOUL1), (-1, -1, SOUL1), (1, -1, SOUL1), (-1, 1, SOUL1),
                      (2, 0, VOID), (-2, 0, VOID), (0, 2, VOID), (0, -2, VOID)):
        bd.putpixel((gx + dx, gy + dy), c)


claw(0, 0, 1, 1); claw(W - 1, 0, -1, 1); claw(0, H - 1, 1, -1); claw(W - 1, H - 1, -1, -1)

# 6) cimier à cornes (haut, centre) et fermoir-crâne (bas, centre)
SKULL = [
    "......######......",
    "....##++++++##....",
    "...#++++++++++#...",
    "..#++--++++--++#..",
    "..#+#OO#++#OO#+#..",
    "###+#OO#++#OO#+###",
    "#++++##+--+##++++#",
    "###+++#-##-#+++###",
    "...#+#+#++#+#+#...",
    "....##########....",
]
PAL = {"#": VOID, "+": IRON3, "-": IRON1, "o": SOUL1, "O": SOUL3}


def stamp(pattern, ox, oy):
    for j, row in enumerate(pattern):
        for i, ch in enumerate(row):
            if ch in PAL:
                bd.putpixel((ox + i, oy + j), PAL[ch])


stamp(SKULL, W // 2 - 9, H - 10)
# Épines de fer le long du bord haut et du bord bas (hors de la plaque du nom).
for x in list(range(14, W - 14, 6)):
    for k, c in ((0, IRON3), (1, IRON2), (2, IRON1)):
        bd.putpixel((x, 3 + k), c)
        if abs(x - W // 2) > 12:
            bd.putpixel((x, H - 4 - k), c)
# Bord extérieur ébréché : des éclats manquent, le fer est vieux.
for i in range(70):
    r = random.Random(900 + i)
    side = r.randrange(4)
    pos = r.randrange(32, (W if side < 2 else H) - 32)
    ln = r.randrange(2, 6)
    for q in range(ln):
        dep = 1 if q in (0, ln - 1) else 2
        for e in range(dep):
            x, y = [(pos + q, e), (pos + q, H - 1 - e), (e, pos + q), (W - 1 - e, pos + q)][side]
            bd.putpixel((x, y), (0, 0, 0, 0))
        x, y = [(pos + q, dep), (pos + q, H - 1 - dep), (dep, pos + q), (W - 1 - dep, pos + q)][side]
        bd.putpixel((x, y), VOID)
save(bd, "border.png")

# ============================================================ plaque du nom : médaillon couronné + lame
plate = Image.new("RGBA", (150, 26), (0, 0, 0, 0))
pd = ImageDraw.Draw(plate)
# la lame : se termine en pointe, comme une épée couchée
blade = [(18, 5), (138, 5), (149, 13), (138, 20), (18, 20)]
pd.polygon(blade, fill=ASH1, outline=VOID)
for x in range(19, 140):
    plate.putpixel((x, 6), mix(SOUL0, ASH2, 0.3))
    plate.putpixel((x, 19), ASH0)
for x in range(30, 146, 1):
    if plate.getpixel((x, 13))[3] and x > 128:
        plate.putpixel((x, 13), SOUL1 if x % 2 else SOUL0)  # fil d'âme vers la pointe
# le médaillon : un écu à pointes (couronne de cinq piques)
med = [(2, 6), (5, 1), (8, 5), (12, 0), (16, 5), (19, 1), (22, 6), (23, 18), (12, 25), (1, 18)]
pd.polygon(med, fill=IRON1, outline=VOID)
pd.polygon([(5, 8), (19, 8), (19, 17), (12, 22), (5, 17)], fill=ASH0, outline=IRON0)
FL = ["  #  ", " ### ", " #o# ", "#ooo#", "#o*o#", " ### "]
for j, row in enumerate(FL):
    for i, ch in enumerate(row):
        c = {"#": SOUL1, "o": SOUL2, "*": SOUL3}.get(ch)
        if c:
            plate.putpixel((10 + i, 10 + j), c)
save(plate, "name_plate.png")


# ============================================================ barre de défilement : une vertèbre
def vertebra(body, hi):
    im = Image.new("RGBA", (6, 27), (0, 0, 0, 0))
    for y in range(27):
        seg = y % 9
        for x in range(6):
            if seg in (0, 8) and x in (0, 5):
                continue
            c = body
            if x == 0 or seg == 1:
                c = hi
            if x == 5 or seg == 7:
                c = VOID
            if seg == 8:
                c = VOID if x in (1, 4) else mix(body, VOID, 0.4)
            im.putpixel((x, y), c)
    for y in (4, 13, 22):
        im.putpixel((2, y), SOUL3 if body == SOUL1 else SOUL1)
        im.putpixel((3, y), SOUL3 if body == SOUL1 else SOUL1)
    return im


save(vertebra(BONE[:3] + (255,) if False else IRON1, IRON3), "scroll_bar.png")
save(vertebra(SOUL1, SOUL3), "scroll_bar/pressed.png")
slot = Image.new("RGBA", (8, 134), VOID)
for y in range(1, 133):
    for x in range(1, 7):
        slot.putpixel((x, y), mix(ASH0, VOID, 0.4))
for y in range(3, 131, 6):
    for (x, yy) in ((3, y), (4, y), (2, y + 1), (5, y + 1), (2, y + 2), (5, y + 2), (3, y + 3), (4, y + 3)):
        slot.putpixel((x, yy), IRON0)
    slot.putpixel((3, y + 4), mix(SOUL0, VOID, 0.3))
save(slot, "scroll_bar/slot.png")
