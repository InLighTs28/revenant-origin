![Revenant](assets/icon.png)

# Revenant · The Ironbound

*The grey had no feast hall. So I built my own, soul by soul.*

An origin for **Origins** (Minecraft **1.21.1**, **NeoForge**): a soul bound into iron. Your armor is your body, you feed on souls, you raise the shadows of the fallen into a Legion, and beyond the veil an empty grey realm waits for you to build it.
**There is only one Revenant per world.**

Inspired by the ideas (never the names, art or texts) of Runeterra's revenants and of *Solo Leveling*.

> **Alpha**: nothing is balanced, nothing has been tested in game yet.

## Learn from it

This repository is meant to be **studied**. Start here:

| Document | What it is |
|---|---|
| [`docs/DESIGN.md`](docs/DESIGN.md) | The design: fantasy, core loop, non-linearity, server balance. *(French)* |
| [`docs/GUIDE_LECTURE.md`](docs/GUIDE_LECTURE.md) | Reading guide: which file to open first, the techniques each one shows, how to make your own origin. *(French)* |
| [`docs/FIGURA.md`](docs/FIGURA.md) | The hollow-armor Figura avatar. *(French)* |

## Content

| Folder | What | Install in |
|---|---|---|
| [`datapack/`](datapack) | **Revenant**: the origin, powers, functions, the Ashen Reach dimension, the Path tree | `saves/<world>/datapacks/` |
| [`resourcepack/`](resourcepack) | **Revenant - Resources**: texts (EN/FR), shadow skins, icons | `resourcepacks/` |
| [`figura/revenant/`](figura/revenant) | Optional Figura avatar (hollow armor) | `figura/avatars/` |
| [`tools/`](tools) | The generator that writes the packs, the static checker, the zip/jar builders | — |

**Requirements:** Origins 1.55.0+ and Apoli 1.147.0+ (NeoForge 1.21.1, Overgrown's builds). Since Apoli 1.142 the datapack zip also carries the resources, so the resource pack is optional.

## Rebuild

```powershell
python -X utf8 tools/gen/rvn_build.py datapack resourcepack
python -X utf8 tools/gen/rvn_art.py datapack resourcepack assets
python -X utf8 tools/gen/rvn_check.py datapack
```

## Versions

Current version in [`VERSION`](VERSION), history in [`CHANGELOG.md`](CHANGELOG.md). Tags `vX.Y.Z` (alpha/beta: `vX.Y.Z-alpha.N`).

## Licence

Code (JSON, mcfunction, Lua, Python) under **MIT**: copy the patterns, build your own origin. Art, name and texts: **All Rights Reserved**. See [`LICENSE`](LICENSE).
Not affiliated with Riot Games.
