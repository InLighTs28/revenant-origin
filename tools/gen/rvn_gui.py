"""Revenant — skin de l'écran d'origine, bannière, séparateur et badges.

Usage : python rvn_gui.py <resource pack> [origins.jar]

Comment ça marche (pour qui veut faire le sien) :
  Origins 1.55 lit le champ "custom_gui" de l'origine : {"background": "rvn:textures/gui/origin"}.
  Dans ce dossier il attend EXACTEMENT les fichiers de son thème par défaut, aux mêmes tailles :
    background.png 176x182 · border.png 176x182 · name_plate.png 150x26
    scroll_bar.png 6x27 · scroll_bar/pressed.png 6x27 · scroll_bar/slot.png 8x134
    impact/none|low|medium|high.png 28x8
  Le plus sûr est donc de partir des images d'Origins (dans le .jar) et de garder leur
  FORME (canal alpha), en ne changeant que la matière (les couleurs). C'est ce que fait ce script.

  La bannière de la description est une image découpée en tranches de 12 px de haut (la hauteur
  d'une ligne de description) : chaque tranche devient un caractère d'une police bitmap
  (assets/rvn/font/slice.json). La description affiche ces caractères les uns sous les autres.
"""
import json, os, sys, zipfile, io, random
from PIL import Image, ImageDraw

RP = sys.argv[1]
JAR = sys.argv[2] if len(sys.argv) > 2 else r"C:\Users\chris\curseforge\minecraft\Instances\Revenant Origin\mods\origins-1.55.0.jar"
OUT = os.path.join(RP, "assets", "rvn", "textures", "gui", "origin")
rnd = random.Random(1328)

# --- Palette : cendre, fer, âme (pas de gris neutre : tout est teinté bleu-vert ou chaud) ---
VOID = (6, 9, 11, 255)
ASH0 = (9, 14, 16, 255)
ASH1 = (14, 22, 24, 255)
ASH2 = (22, 33, 35, 255)
IRON0 = (35, 42, 50, 255)
IRON1 = (78, 90, 102, 255)
IRON2 = (138, 152, 166, 255)
IRON3 = (205, 216, 226, 255)
SOUL0 = (22, 92, 88, 255)
SOUL1 = (56, 190, 178, 255)
SOUL2 = (111, 236, 222, 255)
SOUL3 = (200, 255, 248, 255)
EMBER = (217, 164, 65, 255)
VIOLET = (150, 112, 220, 255)
BLOOD = (214, 72, 72, 255)
BONE = (232, 225, 207, 255)


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)


def save(im, rel):
    p = os.path.join(OUT, rel) if not rel.startswith("@") else os.path.join(RP, rel[1:])
    os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p)


def default(name):
    with zipfile.ZipFile(JAR) as z:
        data = z.read(f"assets/origins/textures/gui/choose_origin/default/{name}")
    return Image.open(io.BytesIO(data)).convert("RGBA")


# ============================================================ background (176x182)
bg_d = default("background.png")
bg = Image.new("RGBA", bg_d.size, (0, 0, 0, 0))
W, H = bg.size
for y in range(H):
    for x in range(W):
        if bg_d.getpixel((x, y))[3] == 0:
            continue
        t = y / H
        c = mix(ASH1, ASH0, t)
        n = rnd.random()
        if n < 0.025:
            c = mix(c, ASH2, 0.8)          # cendre
        elif n < 0.03:
            c = mix(c, SOUL0, 0.35)        # braise d'âme, très discrète
        bg.putpixel((x, y), c)
# Un cercle runique très effacé derrière le texte (on doit pouvoir lire par-dessus).
d = ImageDraw.Draw(bg)
cx, cy = W // 2, H // 2 + 14
for r, a in ((58, 0.22), (52, 0.12)):
    for i in range(720):
        import math
        ang = i / 720 * 2 * math.pi
        x, y = int(cx + r * math.cos(ang)), int(cy + r * math.sin(ang))
        if 0 <= x < W and 0 <= y < H and bg_d.getpixel((x, y))[3]:
            bg.putpixel((x, y), mix(bg.getpixel((x, y)), SOUL0, a))
for k in range(12):
    ang = k / 12 * 2 * math.pi
    for rr in range(52, 59):
        x, y = int(cx + rr * math.cos(ang)), int(cy + rr * math.sin(ang))
        if 0 <= x < W and 0 <= y < H and bg_d.getpixel((x, y))[3]:
            bg.putpixel((x, y), mix(bg.getpixel((x, y)), SOUL0, 0.3))
save(bg, "background.png")

# ============================================================ border (176x182)
# Couleurs du cadre par défaut : noir = contour, 255 = reflet, 198 = face, 85 = ombre.
bd_d = default("border.png")
bd = Image.new("RGBA", bd_d.size, (0, 0, 0, 0))
MAP = {(0, 0, 0): VOID, (255, 255, 255): IRON3, (198, 198, 198): IRON1, (85, 85, 85): IRON0}
for y in range(H):
    for x in range(W):
        p = bd_d.getpixel((x, y))
        if p[3] == 0:
            continue
        c = MAP.get(p[:3], IRON1)
        if c == IRON1 and rnd.random() < 0.12:
            c = mix(IRON1, IRON0, 0.5)     # fer piqué
        bd.putpixel((x, y), c)


def face(x, y):
    return bd.getpixel((x, y))[3] and bd.getpixel((x, y))[:3] in (IRON1[:3], mix(IRON1, IRON0, 0.5)[:3])


# Rivets le long du cadre (sur la face du métal, au milieu de son épaisseur).
def rivet(x, y, glow=False):
    core = SOUL2 if glow else IRON2
    for dx, dy, c in ((0, 0, core), (1, 0, IRON0), (0, 1, IRON0), (1, 1, VOID), (-1, 0, IRON3), (0, -1, IRON3)):
        if 0 <= x + dx < W and 0 <= y + dy < H and bd.getpixel((x + dx, y + dy))[3]:
            bd.putpixel((x + dx, y + dy), c)


for x in range(16, W - 12, 18):
    rivet(x, 4); rivet(x, H - 5)
for y in range(16, H - 12, 18):
    rivet(4, y); rivet(W - 5, y)
# Coins : un œil d'âme serti.
for (x, y) in ((4, 4), (W - 5, 4), (4, H - 5), (W - 5, H - 5)):
    rivet(x, y, True)
# Fil d'âme intérieur : une ligne cyan juste à l'intérieur du cadre.
for y in range(H):
    for x in range(W):
        p = bd.getpixel((x, y))
        if p[3] and p[:3] == VOID[:3]:
            # contour INTÉRIEUR : le pixel voisin vers le centre est transparent
            ix = x + (1 if x < W // 2 else -1)
            iy = y + (1 if y < H // 2 else -1)
            inner = (0 <= ix < W and bd.getpixel((ix, y))[3] == 0 and 9 <= y < H - 9) or \
                    (0 <= iy < H and bd.getpixel((x, iy))[3] == 0 and 9 <= x < W - 9)
            if inner:
                bd.putpixel((x, y), SOUL0)
# Fermoir en haut : un petit heaume au centre du bord supérieur.
HELM_S = ["  ####  ",
          " #+##+# ",
          "#+####+#",
          "#o#  #o#",
          "##+##+##",
          " #+  +# "]
hx = W // 2 - 4
for j, row in enumerate(HELM_S):
    for i, ch in enumerate(row):
        if ch == "#":
            bd.putpixel((hx + i, 1 + j), IRON2)
        elif ch == "+":
            bd.putpixel((hx + i, 1 + j), IRON0)
        elif ch == "o":
            bd.putpixel((hx + i, 1 + j), SOUL3)
save(bd, "border.png")

# ============================================================ name_plate (150x26)
np_d = default("name_plate.png")
NW, NH = np_d.size
plate = Image.new("RGBA", np_d.size, (0, 0, 0, 0))
for y in range(NH):
    for x in range(NW):
        p = np_d.getpixel((x, y))
        if p[3] == 0:
            continue
        dark = sum(p[:3]) < 120
        if dark:
            plate.putpixel((x, y), VOID)
        else:
            knob = x < 25
            base = mix(IRON1, IRON0, 0.35) if knob else mix(ASH2, ASH1, y / NH)
            plate.putpixel((x, y), base)
# Reflet supérieur et ombre inférieure (relief).
for y in range(NH):
    for x in range(NW):
        p = plate.getpixel((x, y))
        if p[3] and p[:3] != VOID[:3]:
            up = plate.getpixel((x, y - 1)) if y > 0 else (0, 0, 0, 0)
            dn = plate.getpixel((x, y + 1)) if y < NH - 1 else (0, 0, 0, 0)
            if up[:3] == VOID[:3] or up[3] == 0:
                plate.putpixel((x, y), IRON2 if x < 25 else mix(SOUL0, ASH2, 0.4))
            elif dn[:3] == VOID[:3] or dn[3] == 0:
                plate.putpixel((x, y), IRON0 if x < 25 else ASH0)
# Le médaillon : une flamme d'âme.
FLAME = ["    #    ",
         "   ##    ",
         "   ###   ",
         "  ##o##  ",
         "  #ooo#  ",
         " ##ooo## ",
         " #oo*oo# ",
         " #o***o# ",
         "  #o*o#  ",
         "   ###   "]
fx, fy = 8, 8
for j, row in enumerate(FLAME):
    for i, ch in enumerate(row):
        c = {"#": SOUL1, "o": SOUL2, "*": SOUL3}.get(ch)
        if c:
            plate.putpixel((fx + i, fy + j), c)
# Ligne d'âme pointillée en bout de plaque.
for x in range(132, 146, 3):
    plate.putpixel((x, 13), SOUL1)
save(plate, "name_plate.png")

# ============================================================ scroll bar
def bar(core, hi):
    im = Image.new("RGBA", (6, 27), (0, 0, 0, 0))
    for y in range(27):
        for x in range(6):
            c = core
            if x == 0 or y == 0:
                c = hi
            if x == 5 or y == 26:
                c = VOID
            im.putpixel((x, y), c)
    for y in (11, 13, 15):
        for x in (2, 3):
            im.putpixel((x, y), SOUL2 if core != SOUL1 else SOUL3)
    return im


save(bar(IRON1, IRON2), "scroll_bar.png")
save(bar(SOUL1, SOUL3), "scroll_bar/pressed.png")
slot = Image.new("RGBA", (8, 134), VOID)
for y in range(1, 133):
    for x in range(1, 7):
        slot.putpixel((x, y), ASH0)
# Une chaîne effacée dans la rainure.
for y in range(3, 131, 6):
    for (x, yy) in ((3, y), (4, y), (2, y + 1), (5, y + 1), (2, y + 2), (5, y + 2), (3, y + 3), (4, y + 3)):
        slot.putpixel((x, yy), IRON0)
save(slot, "scroll_bar/slot.png")

# ============================================================ impact (28x8) : trois flammes d'âme
PIP = ["   #    ",
       "  ##    ",
       "  ###   ",
       " ##o#   ",
       " #ooo#  ",
       "#oo*o#  ",
       "#o**o#  ",
       " ####   "]


def impact(n):
    im = Image.new("RGBA", (28, 8), (0, 0, 0, 0))
    for k in range(3):
        lit = k < n
        for j, row in enumerate(PIP):
            for i, ch in enumerate(row):
                if ch == " ":
                    continue
                if lit:
                    c = {"#": SOUL1, "o": SOUL2, "*": SOUL3}[ch]
                else:
                    c = {"#": IRON0, "o": ASH2, "*": ASH2}[ch]
                im.putpixel((k * 10 + 1 + i, j), c)
    return im


for n, name in enumerate(("none", "low", "medium", "high")):
    save(impact(n), f"impact/{name}.png")

# ============================================================ bannière (126x36 → 3 tranches de 12)
BW, BH = 126, 36
ban = Image.new("RGBA", (BW, BH), (0, 0, 0, 0))
HELM = [
    "      ##########      ",
    "    ##++++++++++##    ",
    "   #++##########++#   ",
    "  #+##..........##+#  ",
    "  #+#............#+#  ",
    " #+#..............#+# ",
    " #+#..............#+# ",
    " #+################+# ",
    " #+#..oo......oo..#+# ",
    " #+#.oOOo....oOOo.#+# ",
    " #+#..oo......oo..#+# ",
    " #+################+# ",
    " #+#..#..#..#..#..#+# ",
    " #+#..#..#..#..#..#+# ",
    "  #+#.#..#..#..#.#+#  ",
    "  #+#.#..#..#..#.#+#  ",
    "   #+#..........#+#   ",
    "   #+##........##+#   ",
    "    #++########++#    ",
    "     ############     ",
    "       ##    ##       ",
    "      #++#  #++#      ",
    "     ##..#  #..##     ",
]
HX = BW // 2 - len(HELM[0]) // 2
HY = 6
COL = {"#": IRON1, "+": IRON3, ".": VOID, "o": SOUL1, "O": SOUL3}
# Halo d'âme derrière le heaume.
for y in range(BH):
    for x in range(BW):
        dx, dy = (x - BW / 2) / 20, (y - 17) / 15
        r = dx * dx + dy * dy
        if r < 1 and rnd.random() < (1 - r) * 0.35:
            ban.putpixel((x, y), SOUL0)
for j, row in enumerate(HELM):
    for i, ch in enumerate(row):
        if ch != " ":
            ban.putpixel((HX + i, HY + j), COL[ch])
# Les chaînes : de chaque côté, deux chaînes qui tombent en arc vers les bords.
import math


def chain(x0, y0, x1, y1, sag):
    steps = int(abs(x1 - x0))
    for s in range(0, steps, 1):
        t = s / steps
        x = int(x0 + (x1 - x0) * t)
        y = int(y0 + (y1 - y0) * t + sag * math.sin(math.pi * t))
        if 0 <= x < BW and 0 <= y < BH - 1:
            if s % 4 in (0, 1):
                ban.putpixel((x, y), IRON2)
                ban.putpixel((x, y + 1), IRON0)
            elif s % 4 == 2:
                ban.putpixel((x, y), IRON1)


chain(HX + 2, HY + 9, 2, 6, 10)
chain(HX + 2, HY + 13, 6, 24, 6)
chain(HX + len(HELM[0]) - 3, HY + 9, BW - 3, 6, 10)
chain(HX + len(HELM[0]) - 3, HY + 13, BW - 7, 24, 6)
# Cendres qui montent.
for k in range(28):
    x, y = rnd.randrange(BW), rnd.randrange(BH)
    if ban.getpixel((x, y))[3] == 0:
        ban.putpixel((x, y), SOUL2 if k % 3 == 0 else mix(SOUL1, ASH2, 0.4))
FONT_DIR = os.path.join(RP, "assets", "rvn", "textures", "font", "slice")
os.makedirs(FONT_DIR, exist_ok=True)
for k in range(3):
    ban.crop((0, k * 12, BW, k * 12 + 12)).save(os.path.join(FONT_DIR, f"banner_{k}.png"))

# Séparateur (126x12) : un fil de fer, une gemme d'âme au centre.
sep = Image.new("RGBA", (BW, 12), (0, 0, 0, 0))
for x in range(6, BW - 6):
    t = abs(x - BW / 2) / (BW / 2 - 6)
    if rnd.random() > t * 0.9:
        sep.putpixel((x, 6), mix(IRON2, IRON0, t))
GEM = ["  #  ", " #o# ", "#oOo#", " #o# ", "  #  "]
for j, row in enumerate(GEM):
    for i, ch in enumerate(row):
        c = {"#": SOUL1, "o": SOUL2, "O": SOUL3}.get(ch)
        if c:
            sep.putpixel((BW // 2 - 2 + i, 4 + j), c)
for x in (BW // 2 - 12, BW // 2 + 12):
    sep.putpixel((x, 6), SOUL1)
sep.save(os.path.join(FONT_DIR, "divider.png"))

font = {"providers": [
    {"type": "bitmap", "file": f"rvn:font/slice/banner_{k}.png", "height": 12, "ascent": 8,
     "chars": [chr(0xE500 + k)]} for k in range(3)] + [
    {"type": "bitmap", "file": "rvn:font/slice/divider.png", "height": 12, "ascent": 8,
     "chars": [chr(0xE503)]}]}
fp = os.path.join(RP, "assets", "rvn", "font", "slice.json")
os.makedirs(os.path.dirname(fp), exist_ok=True)
with open(fp, "w", encoding="utf-8", newline="\n") as f:
    json.dump(font, f, ensure_ascii=True, indent=2)

# ============================================================ badges (16x16)
GLYPHS = {
    # fer : un heaume
    "iron": (IRON3, ["  ######  ", " #++++++# ", "#++####++#", "#+#....#+#", "#+#o..o#+#", "#+######+#",
                     "#+#.#.#.#+", " #+#.#.#+#", "  #+++++# ", "   ####   "]),
    # âme : une flamme
    "soul": (SOUL2, ["    #     ", "   ##     ", "   ###    ", "  ##+#    ", "  #+++#   ", " ##+++##  ",
                     " #++o++#  ", " #+ooo+#  ", "  #+o+#   ", "   ###    "]),
    # ombre : une capuche et deux yeux
    "shadow": (VIOLET, ["   ####   ", "  #++++#  ", " #++++++# ", " #+#..#+# ", "#+#o..o#+#", "#+#....#+#",
                        "#++#..#++#", "#+++##+++#", " #++++++# ", "  ######  "]),
    # voile : une arche
    "realm": (EMBER, ["  ######  ", " #++++++# ", "#++#..#++#", "#+#....#+#", "#+#.o..#+#", "#+#....#+#",
                      "#+#..o.#+#", "#+#....#+#", "#+#....#+#", "####..####"]),
    # serment : une couronne
    "oath": (EMBER, ["          ", "#   ##   #", "##  ##  ##", "#+#+##+#+#", "#++++++++#", "#+o++++o+#",
                     "#++++++++#", "##########", "#+#+#+#+#+", "          "]),
    # touche : un sceau
    "key": (SOUL2, ["   ####   ", "  #++++#  ", " #+#..#+# ", " #+#..#+# ", "  #++++#  ", "   #++#   ",
                    "   #++#   ", "   #+###  ", "   #++#   ", "   ####   "]),
    # alerte
    "warn": (BLOOD, ["    ##    ", "   #++#   ", "   #++#   ", "  #+##+#  ", "  #+##+#  ", " #++##++# ",
                     " #++++++# ", "#+++##+++#", "#++++++++#", "##########"]),
    # savoir
    "info": (BONE, ["   ####   ", "  #++++#  ", "  #+##+#  ", "   ####   ", "  #####   ", "   #++#   ",
                    "   #++#   ", "   #++#   ", "  #++++#  ", "  ######  "]),
}
BADGE_DIR = os.path.join(RP, "assets", "rvn", "textures", "gui", "badge")
os.makedirs(BADGE_DIR, exist_ok=True)
for name, (tone, g) in GLYPHS.items():
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    # Médaillon : fond cendre, bord de fer, coins coupés.
    for y in range(16):
        for x in range(16):
            corner = (x in (0, 15) and y in (0, 1, 14, 15)) or (y in (0, 15) and x in (0, 1, 14, 15))
            if corner:
                continue
            edge = x in (0, 15) or y in (0, 15)
            im.putpixel((x, y), VOID if edge else (IRON1 if x == 1 or y == 1 else (IRON0 if x == 14 or y == 14 else ASH1)))
    dark = mix(tone, VOID, 0.55)
    for j, row in enumerate(g):
        for i, ch in enumerate(row):
            c = {"#": dark, "+": tone, "o": SOUL3 if name != "warn" else BONE, ".": ASH0}.get(ch)
            if c:
                im.putpixel((3 + i, 3 + j), c)
    im.save(os.path.join(BADGE_DIR, f"{name}.png"))
    if name == "soul":
        # Même médaillon pour la colonne « Veille » de l'arbre des Serments.
        nd = os.path.join(RP, "assets", "rvn", "textures", "gui", "node")
        os.makedirs(nd, exist_ok=True)
        im.save(os.path.join(nd, "soul.png"))

print("gui OK :", OUT)
