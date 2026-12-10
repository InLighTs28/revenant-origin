"""Vérifications automatiques du datapack et du pack de ressources Revenant, sans lancer Minecraft.

    python -X utf8 tools/test/verify.py

Ce que ça vérifie :
  1. chaque JSON se lit ;
  2. chaque « function rvn:… » appelée existe ; une fonction « macro » ($) est toujours appelée avec des arguments ;
  3. chaque objectif de scoreboard utilisé est créé dans rvn:load ;
  4. chaque prédicat, avancement, table de butin, type de dégâts rvn:… cité existe ;
  5. chaque pouvoir listé dans les origines existe ; chaque ressource rvn:… lue par une condition existe ;
  6. chaque texte traduit a un texte de secours, et en_us / fr_fr ont les mêmes clés ;
  7. des simulations : triangulation du rivage des âmes, table de la Possession.
Sortie : la liste des problèmes, et 0 si tout va bien.
"""
import json, math, os, random, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DP = os.path.join(ROOT, "datapack", "data")
RP = os.path.join(ROOT, "resourcepack", "assets")
problems = []


def bad(msg):
    problems.append(msg)


# 1. JSON
for base in (DP, RP):
    for r, _, fs in os.walk(base):
        for f in fs:
            if f.endswith(".json") or f.endswith(".mcmeta"):
                try:
                    json.load(open(os.path.join(r, f), encoding="utf-8"))
                except Exception as e:
                    bad(f"JSON illisible : {os.path.relpath(os.path.join(r, f), ROOT)} ({e})")

# fonctions
FN = {}
fdir = os.path.join(DP, "rvn", "function")
for r, _, fs in os.walk(fdir):
    for f in fs:
        if f.endswith(".mcfunction"):
            name = "rvn:" + os.path.relpath(os.path.join(r, f), fdir)[:-11].replace("\\", "/")
            FN[name] = open(os.path.join(r, f), encoding="utf-8").read()
MACRO = {n for n, t in FN.items() if any(l.startswith("$") for l in t.split("\n"))}
ALLTEXT = "\n".join(FN.values())
for r, _, fs in os.walk(DP):
    for f in fs:
        if f.endswith(".json"):
            ALLTEXT += "\n" + open(os.path.join(r, f), encoding="utf-8").read()

# 2. appels de fonctions
call = re.compile(r"function (rvn:[a-z0-9_/]+)(\s+(with|\{))?")
for n, t in FN.items():
    for line in t.split("\n"):
        if line.lstrip().startswith("#"):
            continue
        for m in call.finditer(line):
            tgt = m.group(1)
            if "$(" in tgt or (line.startswith("$") and line[m.end(1):m.end(1) + 2] == "$("):
                continue
            if tgt not in FN:
                bad(f"{n} appelle {tgt}, qui n'existe pas")
            elif tgt in MACRO and not m.group(2):
                bad(f"{n} appelle la macro {tgt} sans arguments")
for m in re.finditer(r'"function (rvn:[a-z0-9_/]+)', ALLTEXT):
    if m.group(1) not in FN:
        bad(f"un JSON appelle {m.group(1)}, qui n'existe pas")
for m in re.finditer(r'"function":\s*"(rvn:[a-z0-9_/]+)"', ALLTEXT):
    if m.group(1) not in FN:
        bad(f"une récompense appelle {m.group(1)}, qui n'existe pas")

# 3. objectifs
created = set(re.findall(r"scoreboard objectives add (\S+)", FN.get("rvn:load", "")))
used = set(re.findall(r"(?:players \w+ (?:@\w(?:\[[^\]]*\])?|#\w+) |score @\w |score #\w+ |scores=\{)(rvn\.[a-z0-9_]+)", ALLTEXT))
used |= set(re.findall(r'"objective":\s*"(rvn\.[a-z0-9_]+)"', ALLTEXT))
used |= set(re.findall(r"(rvn\.[a-z0-9_]+)=", ALLTEXT)) & {u for u in re.findall(r"rvn\.[a-z0-9_]+", ALLTEXT)}
for o in sorted(used - created):
    if o.startswith("rvn.") and not o.startswith(("rvn.h_", "rvn.f_")) and o not in ("rvn.cd", "rvn.cm"):
        bad(f"objectif utilisé mais jamais créé : {o}")

# 4. références
def exists(kind, rid, ext=".json"):
    ns, path = rid.split(":", 1)
    return os.path.exists(os.path.join(DP, ns, kind, path + ext))


for rid in set(re.findall(r"predicate[= ]+(rvn:[a-z0-9_/]+)", ALLTEXT)):
    if not exists("predicate", rid):
        bad(f"prédicat manquant : {rid}")
for rid in set(re.findall(r"advancement (?:grant|revoke) @\w only (rvn:[a-z0-9_/]+)", ALLTEXT)):
    if not exists("advancement", rid):
        bad(f"avancement manquant : {rid}")
for rid in set(re.findall(r"damage @\w \S+ (rvn:[a-z0-9_]+)", ALLTEXT)):
    if not exists("damage_type", rid):
        bad(f"type de dégâts manquant : {rid}")
for rid in set(re.findall(r'"table":\s*"(rvn:[a-z0-9_/]+)"', ALLTEXT)):
    if not exists("loot_table", rid):
        bad(f"table de butin manquante : {rid}")

# 5. pouvoirs et ressources
POW = set()
for r, _, fs in os.walk(os.path.join(DP, "rvn", "powers")):
    for f in fs:
        p = "rvn:" + os.path.relpath(os.path.join(r, f), os.path.join(DP, "rvn", "powers"))[:-5].replace("\\", "/")
        POW.add(p)
        d = json.load(open(os.path.join(r, f), encoding="utf-8"))
        if d.get("type") == "apoli:multiple":
            for k, v in d.items():
                if isinstance(v, dict) and "type" in v:
                    POW.add(f"{p}_{k}")
for r, _, fs in os.walk(os.path.join(DP, "rvn", "origins")):
    for f in fs:
        for p in json.load(open(os.path.join(r, f), encoding="utf-8")).get("powers", []):
            if p not in POW:
                bad(f"origine {f} : pouvoir manquant {p}")
for rid in set(re.findall(r'"resource":\s*"(rvn:[a-z0-9_]+)"', ALLTEXT)) | set(re.findall(r"resource\((rvn:[a-z0-9_]+)\)", ALLTEXT)) \
        | set(re.findall(r"apoli:resource \w+ @\w (rvn:[a-z0-9_]+)", ALLTEXT)):
    if rid not in POW:
        bad(f"ressource inconnue : {rid}")

# 6. textes
lang = {l: json.load(open(os.path.join(RP, "rvn", "lang", l + ".json"), encoding="utf-8")) for l in ("en_us", "fr_fr")}
if set(lang["en_us"]) != set(lang["fr_fr"]):
    bad(f"en_us et fr_fr diffèrent : {sorted(set(lang['en_us']) ^ set(lang['fr_fr']))[:10]}")
for n, t in FN.items():
    for m in re.finditer(r'"translate":\s*"([a-z0-9_.$()]+)"(?!\s*,\s*"fallback")', t):
        bad(f"{n} : texte sans secours {m.group(1)}")
    for m in re.finditer(r'"translate":\s*"([a-z0-9_.]+)"', t):
        if m.group(1) not in lang["en_us"]:
            bad(f"{n} : clé absente des langues {m.group(1)}")

# 7. simulations
rng = random.Random(7)
errs = []
for _ in range(2000):
    tx, tz = rng.randint(-3000, 3000), rng.randint(-3000, 3000)
    x0, z0 = rng.randint(-1500, 1500), rng.randint(-1500, 1500)
    q = lambda v: (v // 32) * 32                     # /locate biome cherche sur une grille de 32 blocs
    gx, gz = q(tx), q(tz)
    d = lambda x, z: int(math.floor(math.hypot(gx - x, gz - z)))
    for _pass in range(2):                           # deux passes, comme rvn:nether/descend
        d0, d1, d2 = d(x0, z0), d(x0 + 128, z0), d(x0, z0 + 128)
        x0, z0 = x0 + (d0 * d0 - d1 * d1 + 16384) // 256, z0 + (d0 * d0 - d2 * d2 + 16384) // 256
    errs.append(math.hypot(x0 - tx, z0 - tz))
errs.sort()
med, p95 = errs[len(errs) // 2], errs[int(len(errs) * 0.95)]
print(f"simulation · triangulation du rivage : erreur médiane {med:.0f} blocs, 95 % sous {p95:.0f} blocs "
      f"(le joueur est posé dans un rayon de 8 puis 24 blocs)")
if p95 > 64:
    bad(f"triangulation trop imprécise (95 % : {p95:.0f} blocs)")
print("simulation · Possession (cible → chances, durée) :")
for name, hp, ar in (("zombie", 20, 2), ("squelette", 20, 0), ("enderman", 40, 0), ("piglin brute", 50, 0),
                     ("golem de fer", 100, 0), ("ravageur", 100, 0), ("warden", 500, 0)):
    ch = max(15, min(95, (1000 - hp * 12 - ar * 30) // 10))
    du = max(100, 600 - hp * 4 - ar * 10)
    print(f"   {name:13s} {ch:3d} %   {du / 20:4.1f} s")

print()
if problems:
    print(f"{len(problems)} problème(s) :")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("aucun problème trouvé.")
