"""Vérifications statiques du datapack (sans lancer Minecraft).

- chaque « function rvn:x » appelée existe ;
- chaque ligne contenant $(...) commence par $ (sinon la macro n'est pas remplacée) ;
- chaque objectif rvn.* utilisé est créé dans rvn:load ;
- chaque pouvoir listé dans l'origine existe, et chaque fichier de pouvoir est listé.
Usage : python rvn_check.py <dossier datapack>
"""
import os, re, sys, json

DP = sys.argv[1]
FN = os.path.join(DP, "data", "rvn", "function")
funcs, texts = set(), {}
for d, _, fs in os.walk(FN):
    for f in fs:
        if f.endswith(".mcfunction"):
            name = os.path.relpath(os.path.join(d, f), FN).replace(os.sep, "/")[:-11]
            funcs.add(name)
            texts[name] = open(os.path.join(d, f), encoding="utf-8").read()
# Les pouvoirs appellent aussi des fonctions.
for d, _, fs in os.walk(os.path.join(DP, "data", "rvn", "powers")):
    for f in fs:
        texts["(power) " + f] = open(os.path.join(d, f), encoding="utf-8").read()

errors = []
load = texts.get("load", "")
objs = set(re.findall(r"objectives add (rvn\.\w+)", load))
for name, t in texts.items():
    for m in re.finditer(r"function rvn:([\w/]+)(\$?)", t):
        if m.group(2):  # nom construit par une macro (ex. domain/w/$(w)) : vérifié à l'exécution
            continue
        if m.group(1) not in funcs:
            errors.append(f"{name}: function rvn:{m.group(1)} introuvable")
    if not name.startswith("(power)"):
        for i, line in enumerate(t.split("\n"), 1):
            if "$(" in line and not line.startswith(("$", "#")):
                errors.append(f"{name}:{i}: macro sans $ en début de ligne")
    for o in set(re.findall(r"\b(rvn\.[a-z_]+)\b(?!\$\()", t)):
        if o.startswith("rvn.") and o not in objs and re.search(r"(scoreboard players \w+ \S+ |rvn\.\w+ matches|objective\": \")" + re.escape(o), t):
            errors.append(f"{name}: objectif {o} non créé dans load")

origin = json.load(open(os.path.join(DP, "data", "rvn", "origins", "revenant.json"), encoding="utf-8"))
listed = {p.split(":")[1] for p in origin["powers"]}
# Un pouvoir peut aussi être donné par un nœud de l'arbre des Voies, ou à un clone (champ "powers").
for d, _, fs in os.walk(os.path.join(DP, "data", "rvn")):
    for f in fs:
        if f.endswith(".json"):
            for arr in re.findall(r'"powers": \[([^\]]*)\]', open(os.path.join(d, f), encoding="utf-8").read()):
                listed |= set(re.findall(r'"rvn:([\w/]+)"', arr))
files = {os.path.relpath(os.path.join(d, f), os.path.join(DP, "data", "rvn", "powers")).replace(os.sep, "/")[:-5]
         for d, _, fs in os.walk(os.path.join(DP, "data", "rvn", "powers")) for f in fs}
for p in listed - files:
    errors.append(f"origine : pouvoir {p} introuvable")
for p in files - listed:
    errors.append(f"pouvoir {p} jamais donné par l'origine")

print("\n".join(errors) if errors else "OK", f"({len(funcs)} fonctions, {len(files)} pouvoirs)")
sys.exit(1 if errors else 0)
