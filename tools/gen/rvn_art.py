"""Revenant — textures procédurales (placeholders originaux, aucun asset Riot ni Mojang copié).

Usage : python rvn_art.py <dossier datapack> <dossier resource pack> <dossier assets du dépôt>
Produit : pack.png (les deux packs), icônes des nœuds, fond de l'arbre, peaux des ombres (64×64).
"""
import os, sys, random
from PIL import Image, ImageDraw, ImageFilter

DP, RP, REPO = sys.argv[1:4]
TEX = os.path.join(RP, "assets", "rvn", "textures")


def save(img, *parts):
    p = os.path.join(*parts)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)


def noise_fill(img, box, base, var, rng):
    x0, y0, x1, y1 = box
    px = img.load()
    for y in range(y0, y1):
        for x in range(x0, x1):
            k = rng.randint(-var, var)
            px[x, y] = tuple(max(0, min(255, c + k)) for c in base) + (255,)


# --- pack.png : un heaume vide, deux yeux de feu d'âme ------------------------------
def helm(size=256):
    s = size
    img = Image.new("RGBA", (s, s), (14, 14, 18, 255))
    d = ImageDraw.Draw(img)
    # halo
    glow = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((s * .18, s * .12, s * .82, s * .9), fill=(60, 200, 210, 70))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(s / 10)))
    # coque du heaume
    d.rounded_rectangle((s * .26, s * .18, s * .74, s * .86), radius=int(s * .16), fill=(58, 60, 68, 255), outline=(120, 124, 134, 255), width=max(2, s // 64))
    d.polygon([(s * .5, s * .06), (s * .44, s * .2), (s * .56, s * .2)], fill=(90, 92, 102, 255))
    # fente des yeux
    d.rectangle((s * .3, s * .42, s * .7, s * .5), fill=(8, 8, 10, 255))
    d.rectangle((s * .47, s * .5, s * .53, s * .8), fill=(8, 8, 10, 255))
    eyes = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ed = ImageDraw.Draw(eyes)
    for cx in (.39, .61):
        ed.ellipse((s * (cx - .05), s * .43, s * (cx + .05), s * .49), fill=(110, 255, 240, 255))
    img.alpha_composite(eyes.filter(ImageFilter.GaussianBlur(s / 40)))
    img.alpha_composite(eyes)
    # rivets
    for x in (.32, .68):
        for y in (.28, .62, .76):
            d.ellipse((s * x - s * .015, s * y - s * .015, s * x + s * .015, s * y + s * .015), fill=(150, 154, 164, 255))
    return img


h = helm(256)
save(h.resize((128, 128), Image.LANCZOS), DP, "pack.png")
save(h.resize((128, 128), Image.LANCZOS), RP, "pack.png")
save(h, REPO, "icon.png")
save(helm(400), REPO, "curseforge_logo_static.png")

# --- icônes des nœuds (16×16) ---------------------------------------------------------
ICON = {"root": (120, 124, 134), "iron": (170, 172, 180), "shadow": (150, 90, 220),
        "realm": (90, 200, 210), "key": (230, 180, 70)}
for name, col in ICON.items():
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if name == "iron":
        d.rectangle((4, 2, 11, 13), fill=col + (255,)); d.rectangle((5, 6, 10, 7), fill=(20, 20, 24, 255))
    elif name == "shadow":
        d.ellipse((3, 2, 12, 11), fill=col + (255,)); d.polygon([(3, 8), (12, 8), (10, 14), (7, 12), (5, 14)], fill=col + (255,))
        d.point([(6, 6), (9, 6)], fill=(240, 240, 255, 255))
    elif name == "realm":
        d.rectangle((2, 10, 13, 13), fill=col + (255,)); d.rectangle((4, 4, 5, 10), fill=col + (255,)); d.rectangle((10, 4, 11, 10), fill=col + (255,))
        d.point([(4, 3), (11, 3)], fill=(200, 255, 255, 255))
    elif name == "key":
        d.polygon([(8, 1), (14, 8), (8, 14), (2, 8)], fill=col + (255,)); d.polygon([(8, 5), (11, 8), (8, 11), (5, 8)], fill=(40, 30, 10, 255))
    else:
        d.rounded_rectangle((3, 2, 12, 13), radius=3, fill=col + (255,)); d.rectangle((4, 6, 11, 7), fill=(10, 10, 12, 255))
        d.point([(6, 6), (9, 6)], fill=(110, 255, 240, 255))
    save(img, TEX, "gui", "node", name + ".png")

# --- fond de l'arbre : cendre grise (16×16, répété) -------------------------------------
rng = random.Random(7)
bg = Image.new("RGBA", (16, 16))
noise_fill(bg, (0, 0, 16, 16), (40, 41, 46), 6, rng)
for _ in range(5):
    bg.putpixel((rng.randrange(16), rng.randrange(16)), (95, 96, 104, 255))
save(bg, TEX, "gui", "advancements", "ash.png")

# --- peaux des ombres (format joueur 64×64) ---------------------------------------------
SKINS = {
    "soldier": ((34, 28, 48), (150, 90, 220)),
    "tracker": ((22, 36, 40), (90, 230, 210)),
    "colossus": ((40, 42, 50), (120, 160, 255)),
    "crowned": ((36, 30, 26), (255, 190, 80)),
    "deafened": ((14, 28, 34), (60, 240, 255)),
    "tide": ((18, 36, 34), (110, 255, 190)),
    "wings": ((26, 16, 34), (220, 120, 255)),
}
BASE_BOXES = [(0, 0, 32, 16), (16, 16, 40, 32), (40, 16, 56, 32), (0, 16, 16, 32),
              (16, 48, 32, 64), (32, 48, 48, 64)]  # tête, corps, bras D, jambe D, jambe G, bras G
for i, (name, (base, eye)) in enumerate(SKINS.items()):
    r = random.Random(100 + i)
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    for box in BASE_BOXES:
        noise_fill(img, box, base, 7, r)
    d = ImageDraw.Draw(img)
    # yeux (face avant de la tête : x 8-15, y 8-15)
    d.point([(9, 12), (10, 12), (13, 12), (14, 12)], fill=eye + (255,))
    d.point([(9, 11), (14, 11)], fill=tuple(c // 2 for c in eye) + (255,))
    # plaques : côtes de lumière sur le torse (face avant : x 20-27, y 20-31)
    for y in (22, 25, 28):
        d.line([(21, y), (26, y)], fill=tuple(min(255, b + 40) for b in base) + (255,))
    d.line([(23, 20), (24, 31)], fill=tuple(c // 3 for c in eye) + (255,))
    # couronne / ailes : un détail par légendaire sur le calque du chapeau (x 40-47, y 8-15)
    if name == "crowned":
        for x in range(40, 48, 2):
            d.point([(x, 8), (x, 9)], fill=eye + (255,))
    if name == "wings":
        d.line([(16, 20), (19, 31)], fill=eye + (200,)); d.line([(28, 20), (31, 31)], fill=eye + (200,))
    save(img, TEX, "entity", "shadow", name + ".png")

print("art ok")
