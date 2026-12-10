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
import json, os, sys, zipfile, io, random, math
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


# ============================================================ fond, cadre, plaque, barre
# Dessinés à la main dans rvn_frame.py (formes hors du thème par défaut, mêmes tailles d'images).
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_frame.py"), encoding="utf-8").read())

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

# Les modèles 3D des ombres (rvn_minionart.py) : géométrie, peinture, peaux.
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_minionart.py"), encoding="utf-8").read())
# Le HUD (rvn_hudart.py) : emblème, barres, chiffres, cases de recharge.
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvn_hudart.py"), encoding="utf-8").read())
print("gui OK :", OUT)
