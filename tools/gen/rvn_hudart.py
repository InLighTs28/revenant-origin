# Revenant — les images du HUD (exécuté DANS rvn_gui.py). Voir rvn_hud.py pour leur placement.
#
# Les images sont peintes en HAUTE DÉFINITION : K = 4 pixels de texture par pixel d'interface.
# apoli:overlay les réduit à l'écran (width ≠ region_width → blit mis à l'échelle), donc le rendu reste net
# avec une grande échelle d'interface. Chaque image est d'abord calculée 4 fois plus grande encore (SS),
# puis réduite : les bords sont lissés comme une peinture, pas en escalier.
#
# Le métal : une forme (masque) → une carte de hauteur (masque flouté) → une normale → un éclairage
# venu d'en haut à gauche → une rampe « chrome » (sombre bleuté → argent → blanc) + rayures + contour noir.
import math
import numpy as np
from PIL import ImageFilter, ImageFont

HD = os.path.join(RP, "assets", "rvn", "textures", "gui", "hud")
os.makedirs(HD, exist_ok=True)
for _f in os.listdir(HD):
    os.remove(os.path.join(HD, _f))
K, SS = 4, 4
U = K * SS
FONT = r"C:\Windows\Fonts\cambriab.ttf"


def hsave(im, name):
    im.save(os.path.join(HD, name))


# ------------------------------------------------------------------ outils de forme (unités = pixels d'interface)
def new_mask(w, h):
    return Image.new("L", (int(w * U), int(h * U)), 0)


def P(pts):
    return [(x * U, y * U) for x, y in pts]


def bez(*c, n=40):
    """Courbe de Bézier (2 à 4 points de contrôle)."""
    out = []
    for i in range(n + 1):
        t = i / n
        pts = list(c)
        while len(pts) > 1:
            pts = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(pts, pts[1:])]
        out.append(pts[0])
    return out


def taper(pts, w0, w1):
    """Une corne / une griffe : la courbe épaissie, de w0 à la base jusqu'à w1 à la pointe."""
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(0, i - 1)]
        b = pts[min(len(pts) - 1, i + 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        d = math.hypot(tx, ty) or 1
        nx, ny = -ty / d, tx / d
        w = (w0 + (w1 - w0) * (i / (len(pts) - 1))) / 2
        L.append((x + nx * w, y + ny * w))
        R.append((x - nx * w, y - ny * w))
    return L + R[::-1]


def mir(pts, W):
    return [(W - x, y) for x, y in pts]


def fill(mask, pts, v=255):
    ImageDraw.Draw(mask).polygon(P(pts), fill=v)


def arr(im):
    return np.asarray(im, dtype=np.float32) / 255.0


def blur(a, r):
    im = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8))
    return arr(im.filter(ImageFilter.GaussianBlur(r * U)))


def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def ramp(t, stops):
    t = np.clip(t, 0, 1)
    xs = np.array([s[0] for s in stops], dtype=np.float32)
    out = np.zeros(t.shape + (3,), np.float32)
    for c in range(3):
        out[..., c] = np.interp(t, xs, np.array([s[1][c] for s in stops], dtype=np.float32))
    return out


CHROME = [(0.00, (8, 6, 16)), (0.20, (30, 26, 48)), (0.38, (66, 64, 96)), (0.52, (112, 114, 148)),
          (0.66, (168, 172, 200)), (0.80, (220, 224, 240)), (0.92, (246, 248, 255)), (1.00, (255, 255, 255))]


def noise(shape, scale, seed):
    r = np.random.default_rng(seed)
    h, w = shape
    small = r.random((max(2, h // scale), max(2, w // scale))).astype(np.float32)
    return arr(Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC))


def metal(mask, bevel=1.0, groove=None, seed=1, stops=CHROME, gain=1.0):
    """Peint un masque en métal argenté ciselé. Renvoie un tableau RGBA (0..1) en haute définition."""
    m = arr(mask)
    h = blur(m, bevel)
    gy, gx = np.gradient(h)
    gx, gy = gx * U * 1.6, gy * U * 1.6
    lx, ly, lz = -0.62, -0.62, 0.48
    n = np.sqrt(gx * gx + gy * gy + 1)
    d = (-gx * lx - gy * ly + lz) / n
    t = 0.47 + (d - 0.48) * 1.7 * gain
    # reflets « chrome » : des bandes douces qui suivent le relief, plus un léger brossage
    t = t + 0.10 * np.sin(h * 9.0 + noise(m.shape, 6 * U, seed) * 3.0) + (noise(m.shape, U // 2, seed + 1) - 0.5) * 0.10
    if groove is not None:  # un filet gravé qui suit le bord intérieur, comme sur la référence
        g = smooth(0.0, 0.08, 0.08 - np.abs(blur(m, groove) - 0.62))
        t = t - g * 0.45
    rgb = ramp(t, stops)
    # contour sombre, fin, sur tout le pourtour
    er = blur(m, 0.22)
    edge = np.clip((m - smooth(0.55, 0.95, er)) * 1.6, 0, 1)
    rgb = rgb * (1 - edge[..., None] * 0.9) + np.array([8, 6, 14]) * edge[..., None] * 0.9
    out = np.zeros(m.shape + (4,), np.float32)
    out[..., :3] = rgb / 255.0
    out[..., 3] = m
    return out


def over(dst, src):
    """Composite src par-dessus dst (tableaux RGBA 0..1)."""
    a = src[..., 3:4]
    oa = a + dst[..., 3:4] * (1 - a)
    rgb = (src[..., :3] * a + dst[..., :3] * dst[..., 3:4] * (1 - a)) / np.maximum(oa, 1e-6)
    return np.concatenate([rgb, oa], axis=-1)


def shadow(mask, dx=0.5, dy=0.7, r=0.7, a=0.65):
    m = arr(mask)
    s = blur(m, r)
    oy, ox = int(dy * U), int(dx * U)
    t = np.zeros_like(s)
    t[oy:, ox:] = s[:s.shape[0] - oy, :s.shape[1] - ox]
    s = t
    out = np.zeros(m.shape + (4,), np.float32)
    out[..., 3] = s * a
    return out


def to_img(a):
    """Haute définition → texture finale (réduction SS fois, bords lissés, alpha pré-multiplié)."""
    p = np.clip(a, 0, 1).copy()
    p[..., :3] *= p[..., 3:4]
    H, W = p.shape[:2]
    chans = [Image.fromarray(p[..., c]).resize((W // SS, H // SS), Image.BOX) for c in range(4)]
    q = np.stack([np.asarray(c, dtype=np.float32) for c in chans], axis=-1)
    al = q[..., 3:4]
    q[..., :3] = np.where(al > 1e-4, q[..., :3] / np.maximum(al, 1e-4), 0)
    return Image.fromarray(np.clip(q * 255 + 0.5, 0, 255).astype(np.uint8), "RGBA")


def text_mask(s, w, h, size, dx=0, dy=0):
    m = new_mask(w, h)
    f = ImageFont.truetype(FONT, int(size * U))
    d = ImageDraw.Draw(m)
    bb = d.textbbox((0, 0), s, font=f)
    x = (w * U - (bb[2] - bb[0])) / 2 - bb[0] + dx * U
    y = (h * U - (bb[3] - bb[1])) / 2 - bb[1] + dy * U
    d.text((x, y), s, font=f, fill=255)
    return m


def mask_of(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


# ================================================================== l'emblème (44 x 57)
EW, EH = 44, 57
OUT_HEX = [(22, 2), (38.2, 11.2), (38.2, 31.4), (22, 43.2), (5.8, 31.4), (5.8, 11.2)]
IN_HEX = [(22, 7), (34, 14), (34, 29.2), (22, 38.2), (10, 29.2), (10, 14)]


def emblem_masks():
    frame = new_mask(EW, EH)
    fill(frame, OUT_HEX)
    deco = []
    for side in (0, 1):
        f = (lambda p: p) if side == 0 else (lambda p: mir(p, EW))
        deco += [
            f(taper(bez((8.5, 12.5), (3.5, 10), (2.0, 5), (4.5, 0.3)), 3.8, 0.15)),      # corne haute
            f(taper(bez((6.5, 19.5), (3.8, 18.8), (2.2, 15.2)), 2.2, 0.1)),              # barbe du flanc
            f(taper(bez((6.5, 26.0), (3.6, 25.4), (1.8, 21.8)), 2.2, 0.1)),              # barbe du flanc
            f(taper(bez((12, 37), (4.0, 40), (5.0, 50), (12.5, 56.5)), 4.6, 0.2)),       # grand croissant
            f(taper(bez((17.5, 40), (12.5, 44.5), (15.0, 51), (18.8, 56.5)), 3.4, 0.15)),# lame intérieure
        ]
    deco.append(taper(bez((22, 3.5), (22, 1.5), (22, 0)), 2.2, 0.1))                      # fleuron
    deco.append([(11.5, 35), (32.5, 35), (28.5, 43.5), (22, 47), (15.5, 43.5)])            # collier sous l'écu
    deco.append([(20.0, 41), (24.0, 41), (22.7, 52), (22, 57), (21.3, 52)])            # lame centrale
    deco.append([(22, 45), (24.6, 47.5), (22, 50), (19.4, 47.5)])                         # garde
    for p in deco:
        fill(frame, p)
    inner = new_mask(EW, EH)
    fill(inner, IN_HEX)
    return frame, inner


def emblem_iron():
    frame, inner = emblem_masks()
    frame_only = mask_of(arr(frame) - arr(inner))
    out = shadow(frame)
    # le creux : violet-noir, plus clair au centre, ombre portée sous le rebord du haut
    im = arr(inner)
    H, W = im.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rr = np.sqrt((xx - 22 * U) ** 2 + (yy - 23 * U) ** 2) / (14 * U)
    base = ramp(1 - rr * 0.9, [(0, (12, 8, 18)), (0.6, (26, 18, 36)), (1, (48, 36, 64))])
    lip = 1 - blur(np.roll(im, int(1.4 * U), 0) * im, 0.9)
    base = base * (1 - np.clip(lip, 0, 1)[..., None] * 0.75)
    core = np.zeros(im.shape + (4,), np.float32)
    core[..., :3] = base / 255.0
    core[..., 3] = im
    out = over(out, core)
    out = over(out, metal(frame_only, bevel=0.9, groove=1.1, seed=11))
    return out


def spectral(a):
    """La même pièce, devenue spectre : l'argent vire au bleu d'âme, translucide, avec un halo."""
    lum = a[..., 0] * 0.3 + a[..., 1] * 0.55 + a[..., 2] * 0.15
    rgb = ramp(lum * 1.15, [(0, (2, 16, 22)), (0.35, (16, 84, 96)), (0.7, (110, 236, 222)), (1, (225, 255, 252))])
    g = blur(a[..., 3], 1.2)
    out = np.zeros(a.shape, np.float32)
    out[..., :3] = np.array([60, 230, 215]) / 255.0
    out[..., 3] = g * 0.55
    s = np.zeros(a.shape, np.float32)
    s[..., :3] = rgb / 255.0
    s[..., 3] = a[..., 3] * 0.88
    return over(out, s)


iron = emblem_iron()
em = Image.new("RGBA", (EW * K * 2, EH * K), (0, 0, 0, 0))
em.paste(to_img(iron), (0, 0))
em.paste(to_img(spectral(iron)), (EW * K, 0))
hsave(em, "emblem.png")

# ================================================================== chiffres romains d'Emprise (6 cases 20 x 14)
NW, NH = 22, 16
BONE_RAMP = [(0.0, (30, 24, 34)), (0.3, (110, 100, 104)), (0.55, (196, 188, 178)), (0.75, (236, 230, 216)),
             (1.0, (255, 252, 244))]
num = Image.new("RGBA", (NW * K * 6, NH * K), (0, 0, 0, 0))
for k, s in enumerate(["·", "I", "II", "III", "IV", "V"]):
    if s == "·":
        tm = new_mask(NW, NH)
        fill(tm, [(11, 4.5), (14.5, 8), (11, 11.5), (7.5, 8)])
    else:
        tm = text_mask(s, NW, NH, 15)
    a = over(shadow(tm, 0.35, 0.55, 0.45, 0.9), metal(tm, bevel=0.35, seed=20 + k, stops=BONE_RAMP, gain=0.9))
    num.paste(to_img(a), (k * NW * K, 0))
hsave(num, "numerals.png")

# ================================================================== la double lame (122 x 28)
BW_, BH_ = 122, 30
W1 = [(6, 6), (113, 6), (107.3, 14), (6, 14)]    # fenêtre de l'Ancrage (8 de haut)
W2 = [(6, 18), (99, 18), (94.7, 24), (6, 24)]    # fenêtre des âmes (6 de haut)
F1, F2 = 107, 93                                 # largeur utile des remplissages


def bars_frame():
    m = new_mask(BW_, BH_)
    fill(m, [(0, 3), (120.5, 3), (110.5, 17), (0, 17)])
    fill(m, [(0, 16), (104, 16), (96.5, 27), (0, 27)])
    fill(m, taper(bez((5, 3.6), (12, 0.2), (24, -0.2), (36, 1.0)), 3.4, 0.12))     # aileron du haut
    fill(m, taper(bez((5, 26.4), (12, 29.6), (22, 29.8)), 2.6, 0.12))              # aileron du bas
    fill(m, taper(bez((97, 26.0), (95, 28.6), (89, 29.7)), 2.2, 0.1))              # crochet du bas
    win = new_mask(BW_, BH_)
    fill(win, W1)
    fill(win, W2)
    frame_only = mask_of(arr(m) - arr(win))
    out = shadow(m)
    out[..., 3] *= (1 - arr(win))  # pas d'ombre dans les fenêtres : les barres sont dessous
    out = over(out, metal(frame_only, bevel=0.8, groove=0.9, seed=31))
    return out


hsave(to_img(bars_frame()), "frame.png")


def bar_fill(w, h, top, mid, bot, streak, seed):
    H, W = int(h * U), int(w * U)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ty = yy / H
    rgb = ramp(1 - ty, [(0, bot), (0.55, mid), (0.85, top), (1, top)])
    # reflet brillant sous le bord haut, ombre en bas
    rgb = rgb + 70 * smooth(0.12, 0.0, np.abs(ty - 0.2))[..., None]
    rgb = rgb * (1 - 0.45 * smooth(0.7, 1.0, ty))[..., None]
    # éraflures fines, en diagonale
    r = np.random.default_rng(seed)
    im = Image.fromarray(np.zeros((H, W), np.uint8))
    d = ImageDraw.Draw(im)
    for _ in range(int(w * 0.9)):
        x0 = r.uniform(0, W)
        L = r.uniform(1.5, 6) * U
        y0 = r.uniform(0, H)
        d.line([(x0, y0), (x0 + L, y0 + r.uniform(-0.25, 0.25) * U)], fill=int(r.uniform(50, 140)), width=max(1, U // 8))
    sc = arr(im.filter(ImageFilter.GaussianBlur(U * 0.05)))
    rgb = rgb + sc[..., None] * 60
    # l'éclat en croissant vers la fin de la barre (comme sur la référence)
    rr_ = np.random.default_rng(seed + 5).random((3, max(2, int(w / 7)))).astype(np.float32)
    cl = arr(Image.fromarray((rr_ * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC))
    rgb = rgb * (0.84 + 0.30 * cl)[..., None]                                    # nuées étirées dans le verre
    arc = W * 0.86 - ((ty - 0.15) ** 2) * 4.5 * U                                # l'éclat en croissant
    e = np.exp(-(((xx - arc) / (0.45 * U)) ** 2)) * smooth(0.95, 0.2, ty)
    halo = np.exp(-(((xx - arc) / (2.2 * U)) ** 2)) * 0.35
    rgb = rgb + (e + halo)[..., None] * np.array(streak)
    out = np.ones((H, W, 4), np.float32)
    out[..., :3] = np.clip(rgb, 0, 255) / 255.0
    return to_img(out)


hsave(bar_fill(F1, 8, (120, 160, 255), (40, 70, 235), (10, 18, 110), (150, 230, 255), 41), "fill_anchor.png")
hsave(bar_fill(F2, 6, (205, 150, 255), (128, 62, 220), (44, 14, 100), (230, 190, 255), 42), "fill_souls.png")


def track(h):
    """Le vide d'une barre : une bande uniforme en largeur (on peut l'étirer sans rien déformer)."""
    H = int(h * K)
    a = np.zeros((H, K, 4), np.float32)
    for y in range(H):
        t = y / max(1, H - 1)
        c = np.array([10, 9, 20]) * (1 - t) + np.array([28, 24, 46]) * t
        if y < K * 0.75:
            c = c * 0.6
        a[y, :, :3] = c / 255.0
    a[..., 3] = 1
    return Image.fromarray((a * 255).astype(np.uint8), "RGBA")


hsave(track(8), "track_anchor.png")
hsave(track(6), "track_souls.png")


# ================================================================== petites pièces
def gem(w, h, pts, c_on, glow, seed):
    """Une gemme sertie d'argent : état éteint | allumé."""
    sheet = None
    for k in (0, 1):
        m = new_mask(w, h)
        fill(m, pts)
        setting = metal(m, bevel=0.45, seed=seed, gain=0.9)
        inner = new_mask(w, h)
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        fill(inner, [(cx + (x - cx) * 0.55, cy + (y - cy) * 0.55) for x, y in pts])
        ia = arr(inner)
        H, W = ia.shape
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        rr = np.sqrt((xx - (cx - 0.5) * U) ** 2 + (yy - (cy - 0.6) * U) ** 2) / (min(w, h) * 0.35 * U)
        if k:
            rgb = ramp(1 - rr, [(0, tuple(c * 0.35 for c in c_on)), (0.6, c_on), (0.9, glow), (1, (255, 255, 255))])
        else:
            rgb = ramp(1 - rr, [(0, (8, 8, 14)), (1, (40, 38, 56))])
        g = np.zeros((H, W, 4), np.float32)
        g[..., :3] = rgb / 255.0
        g[..., 3] = ia
        a = over(over(shadow(m, 0.3, 0.4, 0.35, 0.8), setting), g)
        if sheet is None:
            sheet = np.zeros((H, W * 2, 4), np.float32)
        sheet[:, k * W:(k + 1) * W] = a
    return to_img(sheet)


SHIELD = [(0.6, 0.5), (4.4, 0.5), (4.4, 3.4), (2.5, 5.5), (0.6, 3.4)]
hsave(gem(5, 6, SHIELD, (90, 210, 230), (200, 255, 250), 51), "pip_iron.png")
DIAMOND = [(3, 0.3), (5.7, 3), (3, 5.7), (0.3, 3)]
hsave(gem(6, 6, DIAMOND, (150, 90, 240), (225, 200, 255), 52), "pip_soul.png")

# l'âme portée : une flamme violette
m = new_mask(6, 7)
fill(m, [(3, 6.8)] + bez((0.6, 5.2), (0.4, 3.2), (2.4, 1.6), (3.4, 0.2)) + bez((3.4, 0.2), (4.6, 1.6), (5.6, 3.4), (5.4, 5.2)) + [(3, 6.8)])
ma = arr(m)
H, W = ma.shape
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
rr = np.sqrt((xx - 3 * U) ** 2 + ((yy - 4.8 * U) * 0.8) ** 2) / (2.8 * U)
rgb = ramp(1 - rr, [(0, (70, 20, 140)), (0.5, (150, 100, 240)), (0.85, (225, 205, 255)), (1, (255, 255, 255))])
fl = np.zeros((H, W, 4), np.float32)
fl[..., :3] = rgb / 255.0
fl[..., 3] = ma
fl = over(shadow(m, 0.3, 0.4, 0.35, 0.8), fl)
hsave(to_img(fl), "soul.png")

# chiffres (âmes portées) : 10 cases de 4 x 7
dg = Image.new("RGBA", (4 * K * 10, 7 * K), (0, 0, 0, 0))
for n in range(10):
    tm = text_mask(str(n), 4, 7, 7.6, dy=0.1)
    a = over(shadow(tm, 0.3, 0.45, 0.35, 0.9), metal(tm, bevel=0.3, seed=60 + n, stops=BONE_RAMP, gain=0.85))
    dg.paste(to_img(a), (n * 4 * K, 0))
hsave(dg, "digits.png")


# ================================================================== cases de recharge (4 x 14x14)
def slot(k):
    m = new_mask(14, 14)
    fill(m, [(3, 0.6), (11, 0.6), (13.4, 3), (13.4, 11), (11, 13.4), (3, 13.4), (0.6, 11), (0.6, 3)])
    for (x, y, dx, dy) in ((0.6, 0.6, 1, 1), (13.4, 0.6, -1, 1), (0.6, 13.4, 1, -1), (13.4, 13.4, -1, -1)):
        fill(m, [(x - dx * 0.4, y - dy * 0.4), (x + dx * 3.2, y + dy * 1.2), (x + dx * 1.2, y + dy * 3.2)])
    inner = new_mask(14, 14)
    fill(inner, [(3.4, 2), (10.6, 2), (12, 3.4), (12, 10.6), (10.6, 12), (3.4, 12), (2, 10.6), (2, 3.4)])
    fm = mask_of(arr(m) - arr(inner))
    ia = arr(inner)
    H, W = ia.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rr = np.sqrt((xx - 7 * U) ** 2 + (yy - 7 * U) ** 2) / (6 * U)
    core = np.zeros((H, W, 4), np.float32)
    core[..., :3] = ramp(1 - rr, [(0, (10, 8, 16)), (1, (36, 28, 52))]) / 255.0
    core[..., 3] = ia
    a = over(over(shadow(m, 0.4, 0.5, 0.5, 0.7), core), metal(fm, bevel=0.5, groove=0.6, seed=70 + k))
    if k == 2:  # le voile : une gemme d'âme
        g = new_mask(14, 14)
        fill(g, [(7, 3.4), (10.4, 7), (7, 10.6), (3.6, 7)])
        rr2 = np.sqrt((xx - 6.6 * U) ** 2 + (yy - 6.4 * U) ** 2) / (3.6 * U)
        gc = np.zeros((H, W, 4), np.float32)
        gc[..., :3] = ramp(1 - rr2, [(0, (10, 70, 80)), (0.6, (60, 200, 200)), (0.9, (200, 255, 250)), (1, (255, 255, 255))]) / 255.0
        gc[..., 3] = arr(g)
        a = over(over(a, shadow(g, 0.25, 0.35, 0.3, 0.8)), gc)
    else:
        tm = text_mask(["I", "II", "", "III"][k], 14, 14, 8.5)
        a = over(over(a, shadow(tm, 0.3, 0.4, 0.3, 0.9)), metal(tm, bevel=0.3, seed=80 + k, stops=BONE_RAMP, gain=0.9))
    return to_img(a)


cd = Image.new("RGBA", (14 * K * 4, 14 * K), (0, 0, 0, 0))
for k in range(4):
    cd.paste(slot(k), (k * 14 * K, 0))
hsave(cd, "cd.png")
hsave(Image.new("RGBA", (K, K), (4, 2, 10, 185)), "cd_mask.png")
