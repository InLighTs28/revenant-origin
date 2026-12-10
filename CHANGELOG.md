# Changelog

## 0.1.0-alpha.1 · First Ash

The first playable draft of the Revenant. Nothing is balanced yet, nothing has been tested in game.

- One Revenant per world (`max_players: 1`).
- The Vessel: your metal armor is your body; without it you are a fading Shade.
- Souls: kill to heal and grow; carried souls are halved on death, banked souls are safe.
- Echoes and **Rise**: raise the shadows of the fallen into your Legion (Ossuary, up to 4 active, they dissolve in daylight).
- The Ashen Reach: your own grey dimension, an Altar, five Dominion tiers, realm works.
- The Three Paths skill tree (Iron, Shadows, Realm) with exclusive keystones.
- Grave Smash, Shell of Sighs, Grasp of the Dead, Ashen Judgment, Veil Crossing, Usurpation.
- English and French texts.

## 0.1.0-alpha.4
- HUD repainted in high definition (4 texture pixels per interface pixel), much closer to the reference: chrome-silver emblem with horns and claws, double blade with slanted ends, glossy blue and violet bars with a light streak, serif numerals.
- Fix: bars no longer use an expression in region_width (Apoli only accepts a fixed integer there, which would have broken the whole HUD). The full bar is drawn, then an empty strip covers the missing part.

## 0.1.0-alpha.3
- Custom HUD (apoli:overlay, no mod): spiked Dominion emblem with roman numeral (turns spectral as a Shade), Anchor and Souls bars in a blade frame, Vessel plates, carried-soul counter, Dark Tide charges, four cooldown slots.
- All default Apoli resource bars hidden.

## 0.1.0-alpha.2
- Origin screen reskin (iron frame, ash background, soul-flame impact, illustrated banner).
- Lore-only descriptions; every rule moved to custom badges.
- The four Oaths (Iron, Shadows, Veil, Vigil) chosen at Dominion 2, renounceable at the Altar.
- Figura avatar removed from this repository (paid content, distributed separately).
- Origin screen v2: chipped hammered-iron frame, corner claws, skull clasp, soul veins, cracked ash ground, crowned name plate, vertebra scroll bar.
- Path tree: clean vanilla icons, ranks I to IV, clear start (oaths) and end (keystones).
- 20 advancements telling the Revenant's story (Dominion I to V, oaths, Rise, Crown of the Dead...).
- Debug menu: /function rvn:debug (operator).
- tools/make_playable.py: rebuild + package a playable version in one command.
