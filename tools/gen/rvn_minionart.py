# Revenant — les modèles 3D des ombres (exécuté DANS rvn_gui.py, après rvn_art.py)
#
# Sans aucun mod en plus : notre version d'Apoli sait afficher des modèles « Bedrock » (.geo.json, le
# format de Blockbench) sur n'importe quelle entité qui a le pouvoir apoli:custom_model_render.
# Les ombres de la Légion sont des clones (apoli:summon_clone) : chaque classe reçoit son modèle
# (voir rvn_v2.py, clone()). Les os nommés head / body / right_arm / left_arm / right_leg / left_leg
# suivent les membres du joueur (« bind_body_parts »), donc le casque bouge avec la tête, etc.
#
# Pour chaque modèle on écrit :
#   assets/rvn/geo/shadow_<classe>.geo.json          la géométrie (des cubes)
#   assets/rvn/textures/entity/shadow/geo/<classe>.png       la peinture (pixel art)
#   assets/rvn/textures/entity/shadow/geo/<classe>_glow.png  ce qui brille dans le noir (yeux, runes)
# et on repeint les peaux des clones (textures/entity/shadow/<classe>.png) : un corps d'ombre veiné d'âme.
#
# DA : esprit / fantôme / ombre. Métal d'ombre (indigo presque noir) aux arêtes spectrales,
# tissu violet en lambeaux, lames pâles, yeux et runes cyan qui brillent.
import json as _json
import random as _rnd

GEO = os.path.join(RP, "assets", "rvn", "geo")
GTEX = os.path.join(RP, "assets", "rvn", "textures", "entity", "shadow", "geo")
SKIN = os.path.join(RP, "assets", "rvn", "textures", "entity", "shadow")
for _d in (GEO, GTEX, SKIN):
    os.makedirs(_d, exist_ok=True)


def _h(s):
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)


# Rampes (sombre → clair)
IRONS = [_h("0b0914"), _h("15122a"), _h("1f1b3a"), _h("2c2a4e"), _h("3f6a80"), _h("8fe6dc")]   # métal d'ombre
CLOTH = [_h("140a24"), _h("21103a"), _h("32195a"), _h("4a2a7e"), _h("6b46a8")]                 # linceul violet
BLADE = [_h("2a3448"), _h("4f6680"), _h("8fb4c8"), _h("cfeef2"), _h("f4fffe")]                 # lame pâle
HORN = [_h("1a1626"), _h("332c44"), _h("5a5070"), _h("8f86a6"), _h("c8c2d8")]                  # corne / os
GLOW = [_h("1f8f8a"), _h("4fe0d0"), _h("b8fff4")]                                               # lueur d'âme
VOIDC = _h("040308")


# ------------------------------------------------------------------ peinture d'une face
def paint_face(img, x0, y0, w, h, mat, rng, face):
    """Remplit une face (w x h pixels) d'une matière, en pixel art : arête claire en haut,
    sombre en bas, quelques rayures. face ∈ up, down, north, south, east, west."""
    for j in range(h):
        for i in range(w):
            if mat == "iron":
                r = IRONS
                c = r[2] if (i + j * 3) % 7 else r[1]
                if j == 0 or face == "up":
                    c = r[4] if face != "down" else r[1]
                if j == h - 1 and face != "up":
                    c = r[0]
                if i == 0 and face not in ("up", "down"):
                    c = r[3]
                if face == "up" and (i == 0 or j == 0):
                    c = r[5]
                if rng.random() < 0.04:
                    c = r[3]
            elif mat == "cloth":
                r = CLOTH
                c = r[3] if j < 2 else r[2] if j < h * 0.5 else r[1]
                if i % 3 == 0:
                    c = r[max(0, CLOTH.index(c) - 1)]
                # lambeaux : le bas est déchiré
                if face in ("north", "south", "east", "west") and j >= h - 3:
                    if (i * 7 + j * 3) % 5 < (j - (h - 4)):
                        c = (0, 0, 0, 0)
            elif mat == "blade":
                r = BLADE
                mid = w // 2 if face in ("up", "down") else h // 2
                k = (i if face in ("up", "down") else j)
                c = r[3] if k == mid else r[2]
                if k in (0, (w if face in ("up", "down") else h) - 1):
                    c = r[4]
                if face in ("east", "west"):
                    c = r[1] if (i + j) % 2 else r[2]
            elif mat == "horn":
                r = HORN
                t = j / max(1, h - 1)
                c = r[3] if t < 0.25 else r[2] if t < 0.6 else r[1]
                if i == 0:
                    c = r[4]
            elif mat == "glow":
                c = GLOW[1] if (i + j) % 2 else GLOW[2]
            else:
                c = VOIDC
            img.putpixel((x0 + i, y0 + j), c)


class Atlas:
    """Range les cubes en « box UV » Bedrock sur une texture, et les peint."""

    def __init__(self, w=128, h=128, seed=3):
        self.w, self.h = w, h
        self.img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.x = self.y = self.row = 0
        self.rng = _rnd.Random(seed)

    def place(self, sx, sy, sz, mat, deco=None):
        W, H = 2 * (sx + sz), sz + sy
        if self.x + W > self.w:
            self.x, self.y, self.row = 0, self.y + self.row, 0
        u, v = self.x, self.y
        assert v + H <= self.h, "atlas plein"
        self.x += W
        self.row = max(self.row, H)
        # faces (disposition box UV de Bedrock / Java)
        F = {"up": (u + sz, v, sx, sz), "down": (u + sz + sx, v, sx, sz),
             "east": (u, v + sz, sz, sy), "north": (u + sz, v + sz, sx, sy),
             "west": (u + sz + sx, v + sz, sz, sy), "south": (u + 2 * sz + sx, v + sz, sx, sy)}
        for f, (fx, fy, fw, fh) in F.items():
            if fw and fh:
                paint_face(self.img, fx, fy, fw, fh, mat, self.rng, f)
        if deco:
            deco(self, F)
        return [u, v]


def cube(at, origin, size, mat, inflate=0.0, deco=None, rot=None, pivot=None):
    sx, sy, sz = (max(1, int(round(s))) if s else 0 for s in size)
    c = {"origin": origin, "size": size, "uv": at.place(sx or 1, sy or 1, sz or 1, mat, deco)}
    if inflate:
        c["inflate"] = inflate
    if rot:
        c["rotation"] = rot
        c["pivot"] = pivot or origin
    return c


# ------------------------------------------------------------------ détails peints
def visor(at, F):
    """Face avant d'un heaume : une fente noire en T, deux yeux qui brillent."""
    fx, fy, fw, fh = F["north"]
    for i in range(1, fw - 1):
        at.img.putpixel((fx + i, fy + 3), VOIDC)
    for j in range(3, fh - 1):
        at.img.putpixel((fx + fw // 2 - 1, fy + j), VOIDC)
        at.img.putpixel((fx + fw // 2, fy + j), VOIDC)
    for ex in (fx + fw // 2 - 3, fx + fw // 2 + 2):
        at.img.putpixel((ex, fy + 3), GLOW[2])
        at.glow.putpixel((ex, fy + 3), GLOW[2])


def hood_face(at, F):
    """Capuche : l'ouverture est un vide, deux yeux au fond."""
    fx, fy, fw, fh = F["north"]
    for j in range(2, fh - 1):
        for i in range(1, fw - 1):
            at.img.putpixel((fx + i, fy + j), VOIDC)
    for ex in (fx + fw // 2 - 2, fx + fw // 2 + 1):
        at.img.putpixel((ex, fy + 4), GLOW[2])
        at.glow.putpixel((ex, fy + 4), GLOW[2])


def runes(at, F):
    """Plastron : une rune d'âme qui brille au centre."""
    fx, fy, fw, fh = F["north"]
    cx, cy = fx + fw // 2, fy + fh // 2 - 1
    for (dx, dy) in ((0, -2), (0, -1), (0, 0), (0, 1), (0, 2), (-1, 0), (1, 0), (-2, -1), (2, -1)):
        at.img.putpixel((cx + dx, cy + dy), GLOW[1])
        at.glow.putpixel((cx + dx, cy + dy), GLOW[1])


def edge_glow(at, F):
    """Lame : le fil brille."""
    for f in ("up",):
        fx, fy, fw, fh = F[f]
        for j in range(fh):
            at.glow.putpixel((fx, fy + j), GLOW[1])
            at.glow.putpixel((fx + fw - 1, fy + j), GLOW[1])


def all_glow(at, F):
    for f, (fx, fy, fw, fh) in F.items():
        for j in range(fh):
            for i in range(fw):
                at.glow.putpixel((fx + i, fy + j), at.img.getpixel((fx + i, fy + j)))


# ------------------------------------------------------------------ les os du joueur (Bedrock)
def bones_of(parts):
    """parts : {nom d'os: [cubes]}. Pivots = ceux du joueur dans Blockbench (Bedrock)."""
    piv = {"head": [0, 24, 0], "body": [0, 24, 0], "right_arm": [-5, 22, 0], "left_arm": [5, 22, 0],
           "right_leg": [-1.9, 12, 0], "left_leg": [1.9, 12, 0]}
    return [{"name": n, "pivot": piv[n], "cubes": cs} for n, cs in parts.items() if cs]


def horn(at, x, y, z, side):
    """Une corne en trois segments qui monte et s'écarte (side = -1 droite, +1 gauche)."""
    s = side
    return [cube(at, [x if s > 0 else x - 3, y, z], [3, 2, 2], "horn"),
            cube(at, [x + 2 if s > 0 else x - 4, y + 2, z], [2, 3, 2], "horn"),
            cube(at, [x + 3 if s > 0 else x - 4, y + 5, z + 0.5], [1, 3, 1], "horn")]


def pauldron(at, side, big=False):
    """Épaulière (side = -1 bras droit, +1 bras gauche), avec une pointe."""
    if big:
        x = -11 if side < 0 else 5
        return [cube(at, [x, 19, -3.5], [6, 6, 7], "iron", deco=None),
                cube(at, [x + 2, 25, -1], [2, 3, 2], "horn"),
                cube(at, [x + 2.5, 28, -0.5], [1, 2, 1], "horn")]
    x = -9 if side < 0 else 4
    return [cube(at, [x, 20, -3], [5, 4, 6], "iron"), cube(at, [x + 1.5, 24, -0.5], [2, 2, 1], "horn")]


def sword(at, x, big=False):
    """Une épée tenue droit devant (le bras pend : la lame pointe vers l'avant, -z)."""
    L = 16 if big else 11
    return [cube(at, [x - 0.5, 10.5, -3.5], [1, 1, 3], "horn"),                 # poignée
            cube(at, [x - 2, 10, -4.5], [4, 2, 1], "iron"),                     # garde
            cube(at, [x - 0.5, 9.5 if not big else 9, -4.5 - L], [1, 3 if not big else 4, L], "blade", deco=edge_glow)]


def save_model(name, at, bones):
    geo = {"format_version": "1.12.0", "minecraft:geometry": [{
        "description": {"identifier": f"geometry.rvn.shadow_{name}", "texture_width": at.w,
                        "texture_height": at.h, "visible_bounds_width": 4, "visible_bounds_height": 4,
                        "visible_bounds_offset": [0, 1.5, 0]},
        "bones": bones}]}
    with open(os.path.join(GEO, f"shadow_{name}.geo.json"), "w", encoding="utf-8", newline="\n") as f:
        _json.dump(geo, f, indent=1)
    at.img.save(os.path.join(GTEX, f"{name}.png"))
    at.glow.save(os.path.join(GTEX, f"{name}_glow.png"))


# ================================================================== 1. Soldat : heaume à cornes, épée, tabard
at = Atlas(seed=11)
save_model("soldier", at, bones_of({
    "head": [cube(at, [-4, 24, -4], [8, 8, 8], "iron", inflate=0.6, deco=visor),
             cube(at, [-0.5, 32.6, -4], [1, 2, 8], "iron")]
            + horn(at, 4.6, 28, -1, +1) + horn(at, -4.6, 28, -1, -1),
    "body": [cube(at, [-4, 14, -2], [8, 10, 4], "iron", inflate=0.5, deco=runes),
             cube(at, [-3, 3, -2.8], [6, 11, 0], "cloth"),
             cube(at, [-4, 4, 2.8], [8, 14, 0], "cloth")],
    "right_arm": pauldron(at, -1) + sword(at, -6),
    "left_arm": pauldron(at, +1),
    "right_leg": [cube(at, [-3.9, 0, -2], [4, 6, 4], "iron", inflate=0.4)],
    "left_leg": [cube(at, [-0.1, 0, -2], [4, 6, 4], "iron", inflate=0.4)],
}))

# ================================================================== 2. Traqueur : capuche, écharpe, deux dagues
at = Atlas(seed=12)
save_model("tracker", at, bones_of({
    "head": [cube(at, [-4, 24, -4], [8, 8, 8], "cloth", inflate=0.7, deco=hood_face),
             cube(at, [-1, 32.4, -5], [2, 1, 4], "cloth")],
    "body": [cube(at, [-4, 18, -2], [8, 6, 4], "cloth", inflate=0.45),
             cube(at, [-3, 6, 2.6], [6, 16, 0], "cloth")],
    "right_arm": [cube(at, [-8, 12, -2], [4, 5, 4], "iron", inflate=0.35),
                  cube(at, [-6.5, 10.5, -10], [1, 2, 7], "blade", deco=edge_glow)],
    "left_arm": [cube(at, [4, 12, -2], [4, 5, 4], "iron", inflate=0.35),
                 cube(at, [5.5, 10.5, -10], [1, 2, 7], "blade", deco=edge_glow)],
    "right_leg": [cube(at, [-3.9, 0, -2], [4, 5, 4], "cloth", inflate=0.3)],
    "left_leg": [cube(at, [-0.1, 0, -2], [4, 5, 4], "cloth", inflate=0.3)],
}))

# ================================================================== 3. Colosse : grand heaume à défenses, masse
at = Atlas(seed=13)
save_model("colossus", at, bones_of({
    "head": [cube(at, [-5, 23, -5], [10, 10, 10], "iron", inflate=0.2, deco=visor)]
            + horn(at, 5.2, 27, -2, +1) + horn(at, -5.2, 27, -2, -1)
            + [cube(at, [-3, 23, -6.5], [1, 3, 1], "horn"), cube(at, [2, 23, -6.5], [1, 3, 1], "horn")],
    "body": [cube(at, [-4, 12, -2], [8, 12, 4], "iron", inflate=0.8, deco=runes),
             cube(at, [-4.5, 2, 3.2], [9, 20, 0], "cloth")],
    "right_arm": pauldron(at, -1, big=True)
                 + [cube(at, [-6.5, 10.5, -14], [1, 1, 12], "horn"),
                    cube(at, [-8.5, 8, -19], [5, 6, 5], "iron", deco=runes)],
    "left_arm": pauldron(at, +1, big=True),
    "right_leg": [cube(at, [-3.9, 0, -2], [4, 7, 4], "iron", inflate=0.6)],
    "left_leg": [cube(at, [-0.1, 0, -2], [4, 7, 4], "iron", inflate=0.6)],
}))

# ================================================================== 4. Légendes : couronne d'âme, cape, grande épée
at = Atlas(seed=14)
crown = [cube(at, [-4.5, 32, -4.5], [9, 1, 9], "iron", deco=all_glow)]
for (x, z) in ((-4.5, -4.5), (3.5, -4.5), (-4.5, 3.5), (3.5, 3.5), (-0.5, -4.5), (-0.5, 3.5), (-4.5, -0.5), (3.5, -0.5)):
    crown.append(cube(at, [x, 33, z], [1, 3 if x == -0.5 or z == -0.5 else 2, 1], "glow", deco=all_glow))
save_model("legend", at, bones_of({
    "head": [cube(at, [-4, 24, -4], [8, 8, 8], "iron", inflate=0.5, deco=visor)] + crown,
    "body": [cube(at, [-4, 13, -2], [8, 11, 4], "iron", inflate=0.6, deco=runes),
             cube(at, [-5, 0, 3], [10, 23, 0], "cloth")],
    "right_arm": pauldron(at, -1, big=True) + sword(at, -6, big=True),
    "left_arm": pauldron(at, +1, big=True),
    "right_leg": [cube(at, [-3.9, 0, -2], [4, 7, 4], "iron", inflate=0.5)],
    "left_leg": [cube(at, [-0.1, 0, -2], [4, 7, 4], "iron", inflate=0.5)],
}))


# ================================================================== les peaux des clones : un corps d'ombre
def shadow_skin(seed, vein):
    """Peau 64x64 : silhouette d'ombre (indigo très sombre), veines d'âme, yeux qui brillent."""
    r = _rnd.Random(seed)
    im = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    base = [_h("0a0812"), _h("110e1e"), _h("181430"), _h("221c40")]
    # zones de la peau (couche principale) : tête, corps, bras, jambes
    zones = [(0, 0, 32, 16), (16, 16, 24, 16), (40, 16, 16, 16), (0, 16, 16, 16), (32, 48, 16, 16), (16, 48, 16, 16)]
    for (x0, y0, w, h) in zones:
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                c = base[(x * 3 + y * 5 + r.randint(0, 2)) % 3]
                if r.random() < 0.035:
                    c = vein
                im.putpixel((x, y), c)
    # visage : yeux (face avant de la tête = 8..16, 8..16)
    for (x, y) in ((10, 12), (13, 12)):
        im.putpixel((x, y), GLOW[2])
    # une veine d'âme qui descend du cœur (face avant du corps = 20..28, 20..32)
    for y in range(21, 31):
        im.putpixel((23 + (y % 3 == 0), y), vein)
    return im


for k, seed, vein in (("soldier", 1, GLOW[0]), ("tracker", 2, CLOTH[4]), ("colossus", 3, GLOW[0]),
                      ("crowned", 4, GLOW[1]), ("deafened", 5, GLOW[1]), ("tide", 6, GLOW[1]), ("wings", 7, GLOW[1])):
    shadow_skin(seed, vein).save(os.path.join(SKIN, f"{k}.png"))
print("ombres : 4 modèles 3D, 7 peaux")
