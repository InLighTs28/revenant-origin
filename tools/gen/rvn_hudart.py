# Revenant — les images du HUD (exécuté DANS rvn_gui.py). Voir rvn_hud.py pour leur placement.
HD = os.path.join(RP, "assets", "rvn", "textures", "gui", "hud")
os.makedirs(HD, exist_ok=True)


def hsave(im, name):
    im.save(os.path.join(HD, name))


def bevel(im, light, dark):
    """Arête claire en haut-gauche, sombre en bas-droite, contour noir autour de la forme."""
    out = im.copy()
    W_, H_ = im.size
    for y in range(H_):
        for x in range(W_):
            if im.getpixel((x, y))[3] == 0:
                continue
            n = lambda dx, dy: (0 <= x + dx < W_ and 0 <= y + dy < H_ and im.getpixel((x + dx, y + dy))[3] > 0)
            if not (n(1, 0) and n(-1, 0) and n(0, 1) and n(0, -1)):
                out.putpixel((x, y), VOID)
            elif not (n(-2, 0) and n(0, -2)):
                out.putpixel((x, y), light)
            elif not (n(2, 0) and n(0, 2)):
                out.putpixel((x, y), dark)
    return out


# ------------------------------------------------------------ emblème 40x48 (fer / spectre)
def emblem(metal, hi, lo, glow):
    im = Image.new("RGBA", (40, 48), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # cornes et pointes extérieures
    d.polygon([(4, 10), (0, 2), (9, 8)], fill=metal)
    d.polygon([(35, 10), (39, 2), (30, 8)], fill=metal)
    d.polygon([(3, 26), (0, 32), (7, 30)], fill=metal)
    d.polygon([(36, 26), (39, 32), (32, 30)], fill=metal)
    # écu : pentagone à pointe basse, longue lame qui descend
    d.polygon([(20, 1), (37, 10), (35, 30), (20, 42), (5, 30), (3, 10)], fill=metal)
    d.polygon([(17, 38), (23, 38), (20, 47)], fill=metal)
    for x0 in (11, 26):  # serres sous l'écu
        d.polygon([(x0, 33), (x0 + 3, 33), (x0 + 1 + (1 if x0 > 20 else -1) * 3, 43)], fill=metal)
    im = bevel(im, hi, lo)
    d = ImageDraw.Draw(im)
    # creux intérieur sombre, cerclé d'âme
    d.polygon([(20, 7), (31, 13), (30, 27), (20, 35), (10, 27), (9, 13)], fill=VOID[:3] + (235,), outline=glow)
    for (x, y) in ((20, 4), (20, 39)):
        im.putpixel((x, y), SOUL3)
    return im


em = Image.new("RGBA", (80, 48), (0, 0, 0, 0))
em.paste(emblem(IRON1, IRON3, IRON0, SOUL1), (0, 0))
ghost = emblem(SOUL0[:3] + (170,), SOUL2[:3] + (200,), SOUL0[:3] + (150,), SOUL3)
em.paste(ghost, (40, 0))
hsave(em, "emblem.png")

# ------------------------------------------------------------ chiffres romains 6 x (16x10)
GLY = {
    "·": ["", "", "", "", "   ##   ", "   ##   "],
    "I": ["###", " # ", " # ", " # ", " # ", " # ", " # ", "###"],
    "V": ["#   #", "#   #", "#   #", " # # ", " # # ", " # # ", "  #  ", "  #  "],
}
def glyph_cols(sym):
    return GLY[sym]
num = Image.new("RGBA", (96, 10), (0, 0, 0, 0))
for k, word in enumerate(["·", "I", "II", "III", "IV", "V"]):
    parts = [GLY[c] for c in (["·"] if word == "·" else list(word))]
    widths = [max((len(r) for r in g), default=0) for g in parts]
    total = sum(widths) + (len(parts) - 1)
    x = k * 16 + (16 - total) // 2
    for g, w in zip(parts, widths):
        for j, row in enumerate(g):
            for i, ch in enumerate(row):
                if ch == "#":
                    num.putpixel((x + i, 1 + j), BONE if j < 6 else SOUL2)
        x += w + 1
hsave(num, "numerals.png")

# ------------------------------------------------------------ cadre des barres 116x24 + rails
fr = Image.new("RGBA", (116, 24), (0, 0, 0, 0))
d = ImageDraw.Draw(fr)
# la lame : se termine en pointe à droite, avec un aileron en haut
d.polygon([(0, 2), (104, 2), (115, 11), (104, 21), (0, 21)], fill=IRON1)
d.polygon([(60, 2), (76, 0), (72, 2)], fill=IRON1)
d.polygon([(84, 21), (98, 23), (94, 21)], fill=IRON1)
fr = bevel(fr, IRON3, IRON0)
# deux rainures transparentes (les remplissages passent dessous)
for (y0) in (5, 13):
    for y in range(y0, y0 + 5):
        for x in range(8, 8 + 94):
            fr.putpixel((x, y), (0, 0, 0, 0))
    for x in range(7, 103):
        fr.putpixel((x, y0 - 1), VOID)
        fr.putpixel((x, y0 + 5), mix(IRON2, IRON1, 0.5))
    fr.putpixel((7, y0 + 2), VOID); fr.putpixel((102, y0 + 2), VOID)
# rivets
for x in (3, 106):
    fr.putpixel((x, 11), SOUL2)
hsave(fr, "frame.png")
tr = Image.new("RGBA", (116, 24), (0, 0, 0, 0))
for y0 in (5, 13):
    for y in range(y0, y0 + 5):
        for x in range(8, 102):
            tr.putpixel((x, y), mix(ASH0, VOID, 0.3)[:3] + (230,))
hsave(tr, "track.png")


def fill(c0, c1, c2):
    im = Image.new("RGBA", (94, 5), (0, 0, 0, 0))
    for x in range(94):
        for y in range(5):
            c = mix(c0, c1, x / 93)
            if y == 1:
                c = mix(c, c2, 0.6)        # reflet
            if y == 4:
                c = mix(c, VOID, 0.45)
            if (x + y * 3) % 11 == 0:
                c = mix(c, c2, 0.35)       # étincelles
            im.putpixel((x, y), c)
    return im


hsave(fill(SOUL0, SOUL1, SOUL3), "fill_anchor.png")
hsave(fill((70, 40, 130, 255), VIOLET, (230, 215, 255, 255)), "fill_souls.png")

# ------------------------------------------------------------ petites pièces
def pips(on, off):
    im = Image.new("RGBA", (10, 5), (0, 0, 0, 0))
    SH = [" ### ", "#####", "#####", "#####", " ### "]
    for k, (c, hi) in enumerate(((off, off), (on, SOUL3 if on != IRON2 else IRON3))):
        for j, row in enumerate(SH):
            for i, ch in enumerate(row):
                if ch == "#":
                    im.putpixel((k * 5 + i, j), hi if (j == 1 and i == 1) else c)
    return im


hsave(pips(IRON2, IRON0), "pip_iron.png")
hsave(pips(SOUL1, IRON0), "pip_soul.png")
so = Image.new("RGBA", (5, 6), (0, 0, 0, 0))
for j, row in enumerate(["  #  ", " ##  ", " ### ", "##o##", "#ooo#", " ### "]):
    for i, ch in enumerate(row):
        if ch != " ":
            so.putpixel((i, j), VIOLET if ch == "#" else (230, 215, 255, 255))
hsave(so, "soul.png")
DIGS = ["###", "# #", "# #", "# #", "# #", "###"], ["  #", "  #", "  #", "  #", "  #", "  #"], \
       ["###", "  #", "###", "#  ", "#  ", "###"], ["###", "  #", "###", "  #", "  #", "###"], \
       ["# #", "# #", "###", "  #", "  #", "  #"], ["###", "#  ", "###", "  #", "  #", "###"], \
       ["###", "#  ", "###", "# #", "# #", "###"], ["###", "  #", "  #", "  #", "  #", "  #"], \
       ["###", "# #", "###", "# #", "# #", "###"], ["###", "# #", "###", "  #", "  #", "###"]
dg = Image.new("RGBA", (40, 6), (0, 0, 0, 0))
for n, g in enumerate(DIGS):
    for j, row in enumerate(g):
        for i, ch in enumerate(row):
            if ch == "#":
                dg.putpixel((n * 4 + i, j), BONE)
hsave(dg, "digits.png")

# ------------------------------------------------------------ cases de recharge 4 x 14x14
ICON = [
    [" #  ", " #  ", " #  ", " #  ", " #  "],                     # I
    ["# # ", "# # ", "# # ", "# # ", "# # "],                     # II
    ["  #  ", " # # ", "#   #", " # # ", "  #  "],                # voile (losange)
    ["# # #", "# # #", "# # #", "# # #", "# # #"],                # III
]
cd = Image.new("RGBA", (56, 14), (0, 0, 0, 0))
for k, g in enumerate(ICON):
    box = Image.new("RGBA", (14, 14), (0, 0, 0, 0))
    bd_ = ImageDraw.Draw(box)
    bd_.polygon([(2, 0), (11, 0), (13, 2), (13, 11), (11, 13), (2, 13), (0, 11), (0, 2)], fill=ASH1)
    box = bevel(box, IRON2, IRON0)
    w = max(len(r) for r in g)
    ox_ = (14 - w) // 2
    for j, row in enumerate(g):
        for i, ch in enumerate(row):
            if ch == "#":
                box.putpixel((ox_ + i, 4 + j), SOUL2 if k != 2 else EMBER)
    cd.paste(box, (k * 14, 0))
hsave(cd, "cd.png")
mk = Image.new("RGBA", (14, 14), (0, 0, 0, 0))
for y in range(14):
    for x in range(14):
        if not ((x in (0, 13) and y in (0, 1, 12, 13)) or (y in (0, 13) and x in (0, 1, 12, 13))):
            mk.putpixel((x, y), VOID[:3] + (175,))
hsave(mk, "cd_mask.png")
