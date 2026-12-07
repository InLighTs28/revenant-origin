"""Revenant — une version jouable en une commande.

Usage : python -X utf8 tools/make_playable.py <dossier de l'instance>

1. régénère le datapack et le resource pack DANS l'instance (générateur + art + écran + vérification) ;
2. recopie les deux packs dans le dépôt (datapack/, resourcepack/) ;
3. fabrique dans <instance>/_publication : Datapack.zip, ResourcePack.zip et le .jar NeoForge,
   au numéro de version du fichier VERSION. Les anciennes versions partent dans _publication/old/.
Le Figura n'est JAMAIS empaqueté ici (contenu payant, distribué à part).
"""
import os, sys, shutil, subprocess, zipfile, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INST = sys.argv[1]
DP = os.path.join(INST, "datapacks", "Revenant")
RP = os.path.join(INST, "resourcepacks", "Revenant - RP")
PUB = os.path.join(INST, "_publication")
VER = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
PY = [sys.executable, "-X", "utf8"]
GEN = os.path.join(ROOT, "tools", "gen")


def run(*a):
    print(">", " ".join(os.path.basename(x) for x in a[2:4]))
    subprocess.run(list(a), check=True, cwd=GEN)


# 1. Régénérer (on vide data/ : tout est produit par le générateur).
shutil.rmtree(os.path.join(DP, "data"), ignore_errors=True)
run(*PY, os.path.join(GEN, "rvn_build.py"), DP, RP)
run(*PY, os.path.join(GEN, "rvn_art.py"), DP, RP, os.path.join(ROOT, "assets"))
run(*PY, os.path.join(GEN, "rvn_gui.py"), RP)
run(*PY, os.path.join(GEN, "rvn_check.py"), DP)

# 2. Copie dans le dépôt.
for src, dst in ((DP, "datapack"), (RP, "resourcepack")):
    d = os.path.join(ROOT, dst)
    shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(src, d)

# 3. Paquets.
os.makedirs(os.path.join(PUB, "old"), exist_ok=True)
for f in glob.glob(os.path.join(PUB, "Revenant-*")):
    if VER not in os.path.basename(f):
        shutil.move(f, os.path.join(PUB, "old", os.path.basename(f)))


def zipdir(src, out):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for base, _, files in os.walk(src):
            for f in files:
                p = os.path.join(base, f)
                z.write(p, os.path.relpath(p, src).replace(os.sep, "/"))


subprocess.run([*PY, os.path.join(ROOT, "tools", "build_datapack.py"), DP, RP,
                os.path.join(PUB, f"Revenant-Datapack-{VER}.zip")], check=True)
zipdir(RP, os.path.join(PUB, f"Revenant-ResourcePack-{VER}.zip"))
subprocess.run([*PY, os.path.join(ROOT, "tools", "build_jar.py"), DP, RP,
                os.path.join(ROOT, "assets", "icon.png"), VER,
                os.path.join(PUB, f"Revenant-NeoForge-{VER}.jar")], check=True)
print("jouable :", VER, "→", PUB)
