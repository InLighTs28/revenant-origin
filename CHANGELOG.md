# Changelog

## 0.1.0-alpha.18 · The Sealed Name

- **The true name is no longer a word.** It is a secret seal that no one ever sees, not even the Revenant. Wherever it shows, it is scrambled. It cannot be said, typed or traded in chat.
- **The Revenant chooses its shape** at the Altar: short or long, and Ash, Soul, Blood or Void. This is all anyone sees of it.
- **Marks of a Name** are the only way the name travels. At the Altar the Revenant can:
  - *Carve a Mark* (10 banked souls) and hand it to whoever it chooses;
  - *Let a Mark fall* (20) at the feet of a random living player;
  - *Burn its name* (60): a new seal, and every Mark in circulation becomes a false name.
- **The Calling** now burns a Mark in the soul campfire. The right seal is a true call. Any other Mark, or a paper renamed at the anvil, is a false call.
- **The Revenant names its terms.** On a true call, the Revenant chooses what it demands:
  - *Years*: 10 levels, for one day.
  - *Blood*: 3 hearts, for three days.
  - *A soul*: nothing now, for one day. If the caller dies during the Pact, the Revenant gets +60 souls.
  
  The caller then accepts or refuses.
- The Scrolls of the Calling now describe the Marks.

## 0.1.0-alpha.17 · The Pact

- **A true-name Calling now binds the Revenant.** When it arrives, the caller has 60 s to name the price: 10 levels (the Pact lasts one day, 20 min) or their blood (−3 hearts, three days, 1 h). They receive a *Sealed Contract*, and the Revenant gets 10 souls.
- **Orders.** The contractor sneaks with the Contract in hand to open the menu:
  - *Come*: the Revenant is torn to their side after a 5-second warning. Once a minute.
  - *Guard me*: for 3 min. Within 24 blocks, the contractor gets Resistance and the Revenant Strength. Beyond 48 blocks, the Pact drains 20 Anchor per second.
  - *Reap for me*: for 3 min, every soul taken gives the contractor 4 XP.
  - *Command*: a free order said in chat. The Revenant must *Obey* or *Break the Pact*.
  - *Release it*: ends the Pact, and the Revenant gets +20 souls.
- **Tithe.** Every mob the contractor kills gives the Revenant 1 soul.
- **Endings.** The Pact can end in three ways:
  - Time runs out.
  - The contractor dies: their soul goes to the Revenant (+25).
  - The Revenant forswears: it loses half the souls it carries, gets Weakness II for 5 min and cannot answer any call for one day. The contractor gets their price back.

## 0.1.0-alpha.16 · Nothing to See Here

- **The secret is kept.** On the origin screen, *Mortal* looks like an ordinary joke origin: bread icon, impact 0, two harmless traits ("Perfectly Ordinary", "Nothing to See Here") and a one-word teaser ("Usually."). The power that triggers the awakening is hidden. Nothing about the Revenant shows until you wake up as one.
- **A living Reach** (new chunks only): broken deepslate columns and stumps, bone pillars, soul lamps, and buried fossils, depending on the biome.
- **Lost souls**: small soul lights drift around the Revenant in the Reach (3 at most). Walking into one gathers it (+2 souls). They fade after 2 minutes. A whisper points at them the first time.

## 0.1.0-alpha.15 · Refused

- **You start mortal.** The origin screen offers *Mortal*: an ordinary life, with no powers. The Revenant can no longer be chosen there. The first killing blow does not kill: a short cinematic plays (*Your heart stops… but something will not let you go*), then you become the Revenant and wake up in the Ashen Reach. There is only one per world: if the place is taken, the mortal really dies.
- **Cinematics.** Every arrival in the Reach (awakening, being undone, the Breach) is now a respawn animation. You appear high above the forecourt, blinded, while it is built. Then you are set down on the plaza as the camera turns slowly toward the spire, with souls and a title. Answering a call plays a short *Summoned* burst. You are frozen and protected while a cinematic plays.
- **Safe arrival.** No more spawning inside the ground. Anywhere in the Reach, someone stuck in rock is pushed back to the surface.
- **The Tide aura** now deals soul damage (`rvn:soul_tide`, 2 per second) that ignores armour and invulnerability frames.
- **Whispers.** The first time something matters (the Reach, the Shade, fading, the first souls, the sun, the dark, Dominion 2), one italic line points the way, once, and never again.
- **The Soul Shore** search now runs two passes (from far, then from close) with a 128-block baseline.
- `tools/test/verify.py` checks JSON, function calls, macros, objectives, references, powers, resources and text fallbacks, and simulates the triangulation and the possession table.

## 0.1.0-alpha.14 · The Forecourt

- **The Reach unmakes the living.** Any creature that is not undead loses 3 HP per second there, crumbling into ash and soul.
- **Soul Sight no longer flickers.** The server decides whether it is dark, with a margin: the sight turns on at light 5 or less and only turns off after 3 s at light 10 or more. The client follows a synced resource, so passing a torch does nothing.
- **The Forecourt.** The Altar now stands on a round plaza with four paths and eight lanterns. To the north rises a black spire crowned with a signal soul fire, and a column of soul fire above it is visible from far away. The Altar menu adds a *Compass of the Altar* that points to it from anywhere in the Reach. Debug: *Rebuild my lobby*.
- **Menus.** The Altar menu now has a frame, sections (Souls, Realm, Vessel, Legion, Oath, Voice, Breach, Ascension) and indents. Every translated text now carries an English fallback, so without the resource pack you read English, never a raw key.
- **Possession depends on the target.** Chance = 100 − 1.2 × max HP − 3 × armour (15 to 95 %). Hold = 30 s − 0.2 s × max HP − 0.5 s × armour (at least 5 s). The actionbar shows both. The Shade's slow falling is gone while possessing.

## 0.1.0-alpha.13 · Soul Sight

- **Soul Sight.** In the dark, the Revenant sees through its own screen filter (a custom post shader): shadows lifted into cold grey-blue, a little colour kept, darker edges. Living beings within 20 blocks are outlined in soul blue, through walls, and only it sees them. This uses no Night Vision and no Glowing effect, and F4 turns the filter off and on.
- **The Ashen Reach has relief.** The flat generator is replaced by a very light noise generator: hills around y 34, wide undulations and a few overhangs, with no caves, ores, water or features. There are five biomes: Ash Plains, Bone Dunes, Sculk Hollows, Basalt Spires and Soul Marsh. A clearing is flattened around each Altar before it is built. In an existing world, chunks that were already generated stay flat.
- **State marks for the companion avatar.** Neutral client-visible marks (scale +0, `rvn:st_*`) report fading, undone, reforming, called, burning and melded. They change only when the state changes.

## 0.1.0-alpha.12 · Bound

- **Bound to one world.** A Revenant is bound to one world (the Overworld at first). No portal will take it: one that tries is thrown back to its last safe ground. The Breach only returns it to the world it is bound to. Answering a call binds it to the caller's world.
- **The Soul Shore.** From the Ashen Reach, the Breach can also descend alone into the Nether, always into a Soul Sand Valley (found with `locate biome` and triangulation). It is then bound to the Nether.
- **In the Nether** it gains Strength and Resistance on soul sand and soul soil. Outside the Valleys it suffers Weakness and loses one carried soul every 10 s. Its shadows lose 2 HP every 10 s there.
- **Lesser calls.** While bound to the Nether, every 3 to 6 minutes a hedge witch or a piglin shaman calls it by a false name. Answering drops it in the Overworld, facing the caller, whose life is owed for one minute (10 souls).
- **Scrolls of the Calling.** The rite is written on five scrolls hidden in structure chests, mostly in the Nether: fortress, bastions, ruined portals, stronghold library, End city, ancient city, mansion, desert pyramid. They are added through NeoForge global loot modifiers, so no vanilla table is overwritten. The soul fire only answers someone who has gathered scrolls I to III. A new advancement tab, *The Calling*, tracks the scrolls.
- Debug: a *Worlds* row with Bind Overworld/Nether/End, Soul Shore, Witch call and the 5 scrolls.

## 0.1.0-alpha.11 · Someone Said My Name

- **The Calling.** The living can summon the Revenant, with vanilla items and no operator rights. They light a soul campfire, write a name on paper (or a name tag) at an anvil, and throw it into the fire, which costs them 3 hearts.
- The Revenant gets the call in chat, with [Answer] / [Refuse] and a 60 s chip on the HUD. Answering crosses the veil to the circle from anywhere, **even while reforming**: being called is the only way back early.
- **True name → a pact.** The caller gets Strength, Resistance and Regeneration for 5 min, and the Revenant gets 10 souls.
- **False name → betrayal.** The caller glows, is weakened and slowed, and their soul is owed for one minute. If the Revenant kills them in time, it gains 25 souls and a notch of **Soul Temper**: +1 attack damage, permanent, up to 5.
- **The Whisper** (Altar, 20 banked souls): every living player hears half of the Revenant's true name, one letter in two, the rest scrambled.
- Debug: a *Calling* row with a true call, a false call, a paper with your true name, and the Whisper.

## 0.1.0-alpha.10 · Unbound

- **The Revenant cannot die.** A killing blow undoes it: you are expelled into the Ashen Reach, in front of your Altar. You keep your inventory, lose half of your carried souls and your Legion, and must **reform** for 30 s (a chip on the HUD counts it down) before the Breach opens.
- **The Breach.** In the Reach, sneak + secondary (or the Altar menu) asks where to go: *Where I was*, *Overworld*, *Nether* or *End*. Each choice takes you to your last safe ground in that dimension, which is remembered every 2 s. If you never went there, you land near the world spawn, on safe ground near 0 0 in the Nether, or on the End's obsidian platform. After a death, *Where I was* means your last safe ground, never the lava that undid you.
- **Spectral skin**: the Revenant's body is now a translucent spirit of deep indigo with light veins, a soul core and smoky limbs. A glowing layer of soul stars drifts slowly through it. A Figura avatar, if present, still takes over.
- Fix: the shadows' 3D models used the wrong field names (`model_location`, `texture_location`), so they would not have shown up.
- Debug: a *Spirit* row with Be undone, Skip reforming and Open the Breach.

## 0.1.0-alpha.9 · Every Second Counted

- **Cooldowns in seconds**: a diamond on cooldown shows the seconds left on a small dark plate, on top of its rising veil.
- **Active timers**: a row of chips under the counters, one per running effect with its seconds left. The chips cover Shadowmeld, Shell of Sighs, the Dark Tide window, Judgment's cooldown, and the time before the nearest echo fades. Chips appear and disappear on their own and close ranks to the left.
- **Debug**: set Dominion directly (0 to V), swap to any oath with its whole branch already bought, empty the tree, and **EVERYTHING AT MAX** (Dominion V, Ascension 250, netherite, full Ossuary, the four legends).

## 0.1.0-alpha.8 · Candles of the Dead

- The soul flames now burn **on** the medallion: they rise from the tip of the central spike, from both horns and from the side fangs. Their base is hidden behind the tip, and only their upper part sways. The flames breathe slowly on a 3-second loop, and embers rise from them.
- An ectoplasm drop swells at the tip of the medallion's tail, then falls.

## 0.1.0-alpha.7 · The Living Seal

- **The HUD is animated** (no mod: Apoli overlays read the world clock). The frames' halo breathes, a soul current flows through both bars, the soul flames above and below flicker, and the heart at the centre of the medallion beats.
- **The four diamonds each have a role**, one per key:
  - top · **Strike** (primary): Grave Smash.
  - right · **Oath** (secondary, standing): your oath's signature, shown with its own icon (shield, crown, moon, lantern, dagger), or a closed seal while you have none.
  - bottom · **Veil** (sneak + secondary): Veil Crossing. It shows an eye in the world and a door in the Ashen Reach, and it dims when you lack the 5 carried souls.
  - left · **Legion** (ternary): Grasp and Rise. Its four tips light up one per raised shadow, and it calls in violet when an echo is close enough to raise.
  - A ready diamond lights its setting and two white sparks circle it. On cooldown, a veil rises and the icon dims.

## 0.1.0-alpha.6 · Thorns and Ectoplasm

- **The HUD breaks out of its straight lines**: horns and fangs on the medallion, a tattered banner, claw-tipped bars with a crest of thorns and ectoplasm drips, a rippling soul current in the bars, and bigger soul flames.
- **Debug menu for every new feature** (`/function rvn:debug`): Ascension (+1, +5, +25, buy a rank, reset), Shroud (Shadowmeld now, node toggles, a 100 HP training dummy whose health shows on screen), Shadows (one echo per 3D model, dismiss), +20 Path points, and a second status line.
- `docs/TESTS.md`: the in-game checklist.

## 0.1.0-alpha.5 · The Faceless Dark

- **The HUD is redrawn in real pixel art**, one texture pixel per screen pixel, in a spirit, ghost and shadow style: a diamond medallion with your four abilities and their cooldowns, a name plate with the Dominion numeral, an Anchor bar, a Souls bar, counters, and soul wisps.
- **Ascension, endless growth.** After Dominion V, banked souls buy Ascension ranks with no ceiling. Each rank costs more (400 + 100 per rank) and the gains slow down (based on the square root of the rank): more health for you, more health and damage for your shadows, and titles at ranks 10, 25, 50, 100 and 250.
- **A fifth oath, the Shroud (assassin).** Shadowmeld: you vanish, and your first blow from the dark deals +6 damage. Its branch has Unseen Edge, Death Mark, Phantom Step, Severance and the keystone The Unseen.
- **Shadows have 3D models** (no extra mod, drawn with Apoli): the soldier gets a horned helm and a sword, the tracker a hood and two daggers, the colossus a tusked helm and a mace, and legends a soul crown and a greatsword. Eyes and runes glow. Their skins are redone as bodies of shadow.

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
