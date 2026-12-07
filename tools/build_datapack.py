"""Build the datapack zip. With Apoli 1.142+ a data pack's assets/ folder is loaded as an always-on resource pack,
so the zip also carries the resource pack's assets: the datapack works alone, and ZyoN - Resources stays optional
(the same files, so having both changes nothing).
Usage: python build_datapack.py <datapack dir> <resourcepack dir> <out.zip>"""
import os, sys, zipfile
dp, rp, out = sys.argv[1:4]
SKIP = ("desktop.ini", "Thumbs.db", ".DS_Store")
n = 0
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for base, tops in ((dp, None), (rp, ("assets",))):
        for d, ds, fs in os.walk(base):
            ds.sort()
            rel = os.path.relpath(d, base).replace(os.sep, "/")
            if tops and rel != "." and rel.split("/")[0] not in tops: continue
            for f in sorted(fs):
                if f in SKIP or (tops and rel == "."): continue
                p = os.path.join(d, f); z.write(p, os.path.relpath(p, base).replace(os.sep, "/")); n += 1
print(os.path.basename(out), n, "files", os.path.getsize(out) // 1024, "KB")
