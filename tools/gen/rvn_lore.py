"""Revenant — les textes de l'écran d'origine.

Règle d'écriture (voir docs/GUIDE_LECTURE.md, « Écrire une origine ») :
  · la DESCRIPTION d'un pouvoir raconte : une ou deux phrases, du lore, aucun chiffre ;
  · les BADGES (les petites icônes à droite du nom) donnent les règles : touches, coûts, valeurs.
  · pas de gris sur fond sombre : os pâle pour le texte, cyan d'âme, or, violet pour les accents.
"""

BONE = "#E8E1CF"      # texte courant
SOUL = "#6FECDE"      # accent : âmes, voile
SOUL_HI = "#C8FFF8"   # citation
EMBER = "#E0B054"     # serments, royaume
VIOLET = "#B49AF0"    # ombres

# Description de l'origine : (clé, couleur, italique, EN, FR). "§div" = séparateur dessiné.
ORIGIN_DESC = [
    ("quote", SOUL_HI, True,
     "“The flesh let go. The soul did not.”",
     "« La chair a lâché prise. L'âme, non. »"),
    ("§div",),
    ("p1", BONE, False,
     "Some souls are too stubborn to cross. This one clung to the world until the world gave it something to hold: cold iron, an empty helm, a body of plates and rivets.",
     "Certaines âmes sont trop têtues pour passer. Celle-ci s'est accrochée au monde jusqu'à ce qu'il lui offre de quoi tenir : du fer froid, un heaume vide, un corps de plaques et de rivets."),
    ("p2", BONE, False,
     "It does not eat, it does not sleep, it does not heal. It gathers. Every death it causes leaves an echo, and every echo becomes a stone of the realm it raises beyond the veil.",
     "Il ne mange pas, il ne dort pas, il ne guérit pas. Il recueille. Chaque mort qu'il cause laisse un écho, et chaque écho devient une pierre du royaume qu'il élève au-delà du voile."),
    ("p3", SOUL, False,
     "Those it fells may rise again under its banner. Those who walk beside it, it keeps.",
     "Ceux qu'il abat peuvent se relever sous sa bannière. Ceux qui marchent à ses côtés, il les garde."),
    ("§div",),
    ("p4", EMBER, False,
     "There is only ever one. At the Threshold it swears an oath: Iron, Shadows, Veil or Vigil.",
     "Il n'y en a jamais qu'un. Au Seuil, il prête serment : le Fer, les Ombres, le Voile ou la Veille."),
]

# Description poétique de chaque pouvoir visible (remplace l'ancienne description technique).
LORE = {
    "vessel": ("Your body is the armor you wear. Every metal plate gives the soul more to hold; strip it all away and you are only a Shade, a cold light that slowly frays.",
               "Ton corps, c'est l'armure que tu portes. Chaque plaque de métal donne à l'âme plus de prise ; retire tout, et tu n'es plus qu'une Ombre, une lueur froide qui s'effiloche."),
    "anchor": ("The thread that ties you to the living. The sun pulls at it; iron and your realm mend it. If it snaps, the veil takes you home.",
               "Le fil qui te retient chez les vivants. Le soleil tire dessus ; le fer et ton royaume le raccommodent. S'il casse, le voile te ramène chez toi."),
    "souls": ("Each life you end tears a soul loose, and you drink it in. What you carry can be lost; what you lay on your Altar is yours forever.",
              "Chaque vie que tu prends libère une âme, et tu la bois. Ce que tu portes peut se perdre ; ce que tu poses sur ton Autel t'appartient pour toujours."),
    "undying": ("The dead know neither hunger nor healing. Bread turns to ash in your helm; only souls and your realm can stitch you back together.",
                "Les morts ne connaissent ni la faim ni la guérison. Le pain se change en cendre dans ton heaume ; seules les âmes et ton royaume peuvent te recoudre."),
    "iron_sinks": ("Water does not forgive iron. Clad in plate, you walk the riverbed instead of swimming.",
                   "L'eau ne pardonne pas au fer. Sous tes plaques, tu marches au fond des rivières au lieu de nager."),
    "dark_tide": ("Blow after blow, ash gathers around you, until it becomes a storm that bites all who come close.",
                  "Coup après coup, la cendre s'amasse autour de toi, jusqu'à devenir une tempête qui mord tous ceux qui t'approchent."),
    "smash": ("You bring your fist down and the ground splits along a line of grave-light. A lone foe bears all of its weight.",
              "Tu abats ton poing et le sol se fend d'une ligne de lumière funèbre. Un ennemi seul en porte tout le poids."),
    "usurp": ("Without a body, borrow one. A Shade can slip into a living creature and wear it for a while.",
              "Sans corps, emprunte-en un. Une Ombre peut se glisser dans une créature vivante et la porter un moment."),
    "shell": ("The violence you deal and endure seeps into your plates as sighs. Release them as a shell, then as healing.",
              "La violence que tu donnes et que tu subis s'infiltre dans tes plaques en soupirs. Libère-les en carapace, puis en soin."),
    "grasp": ("A claw of ash leaves your gauntlet and drags whatever it touches to your feet.",
              "Une griffe de cendre jaillit de ton gantelet et traîne à tes pieds tout ce qu'elle touche."),
    "judgment": ("Some fights deserve no witnesses. You drag your foe into your realm, where no one can save it.",
                 "Certains combats ne méritent pas de témoins. Tu entraînes ton ennemi dans ton royaume, où personne ne peut le sauver."),
    "crossing": ("The veil is thin for you. Step through it to your Altar, and step back to where you left the world.",
                 "Le voile est mince pour toi. Traverse-le jusqu'à ton Autel, et reviens là où tu avais laissé le monde."),
    "arise": ("A slain creature lingers a moment as an echo. Call to it, pay its price, and it may rise again as your shadow.",
              "Une créature abattue s'attarde un instant en écho. Appelle-la, paie son prix, et elle se relèvera peut-être en ombre à ton service."),
    "legion": ("Your shadows sleep in the Ossuary of your realm. Call them to your side, send them back to rest. The sun unmakes them.",
               "Tes ombres dorment dans l'Ossuaire de ton royaume. Appelle-les à tes côtés, renvoie-les au repos. Le soleil les défait."),
}

# Icône de chaque badge (assets/rvn/textures/gui/badge/<icône>.png, dessinées par rvn_gui.py).
SPRITE = {
    "vessel": "iron", "anchor": "soul", "souls": "soul", "tide": "iron", "smash": "key",
    "shell": "iron", "judgment": "realm", "crossing": "realm", "arise": "shadow", "legion": "shadow",
}
SPRITE_FALLBACK = {"passive": "iron", "bar": "soul", "active": "key", "ultimate": "shadow", "info": "info"}

# Badges ajoutés : ce que les anciennes descriptions disaient et que les badges ne disaient pas encore.
# (clé de badge, icône, EN, FR) — écrits avec la convention « §fÉtiquette §8→ §7valeur »,
# recolorée automatiquement (voir recolor() dans rvn_build.py).
EXTRA = {
    "undying": [("undying", "warn",
                 "§c§lTHE UNDYING\n§fNatural regeneration §8→ §cnone\n§fFood §8→ §ccannot eat\n§fHunger §8→ §anever\n§fMending §8→ §7souls, Shell, Throne, your realm",
                 "§c§lLE MORT-VIVANT\n§fRégénération naturelle §8→ §caucune\n§fNourriture §8→ §cimpossible\n§fFaim §8→ §ajamais\n§fSoins §8→ §7âmes, Carapace, Trône, ton royaume")],
    "iron_sinks": [("sinks", "warn",
                    "§c§lIRON SINKS\n§f3+ pieces in water §8→ §csink\n§fShade §8→ §7swims freely",
                    "§c§lLE FER COULE\n§f3+ pièces dans l'eau §8→ §ctu coules\n§fOmbre §8→ §7nage librement")],
    "usurp": [("usurp", "key",
               "§b§lUSURPATION\n§fKey §8→ §7primary, as a Shade\n§fRange §8→ §76 blocks\n§fDuration §8→ §730 s, Anchor frozen\n§fImmune §8→ §7players, bosses\n§fCooldown §8→ §760 s\n§cExperimental",
               "§b§lUSURPATION\n§fTouche §8→ §7active 1, en Ombre\n§fPortée §8→ §76 blocs\n§fDurée §8→ §730 s, Ancrage figé\n§fImmunisés §8→ §7joueurs, boss\n§fRecharge §8→ §760 s\n§cExpérimental")],
    "grasp": [("grasp", "key",
               "§5§lGRASP OF THE DEAD\n§fKey §8→ §7ternary, no echo nearby\n§fRange §8→ §78 blocks, pierces\n§fHit §8→ §74 soul damage, pull\n§fCooldown §8→ §710 s",
               "§5§lÉTREINTE DES MORTS\n§fTouche §8→ §7active 3, sans écho proche\n§fPortée §8→ §78 blocs, transperce\n§fCoup §8→ §74 dégâts d'âme, attraction\n§fRecharge §8→ §710 s")],
    "smash": [("smash2", "warn",
               "§f§lCONDITIONS\n§fNeeds §8→ §72 armor pieces\n§fShape §8→ §7a line of 5 blocks, pierces",
               "§f§lCONDITIONS\n§fDemande §8→ §72 pièces d'armure\n§fForme §8→ §7une ligne de 5 blocs, transperce")],
    "dark_tide": [("tide2", "warn",
                   "§f§lCONDITIONS\n§fNeeds §8→ §71 armor piece",
                   "§f§lCONDITIONS\n§fDemande §8→ §71 pièce d'armure")],
    "crossing": [("crossing2", "key",
                  "§6§lVEIL CROSSING\n§fKey §8→ §7sneak + secondary\n§fFrom the world §8→ §75 carried souls, to your Altar\n§fFrom the Reach §8→ §7back where you left\n§fCooldown §8→ §730 s",
                  "§6§lTRAVERSÉE\n§fTouche §8→ §7accroupi + active 2\n§fDepuis le monde §8→ §75 âmes portées, vers ton Autel\n§fDepuis les Confins §8→ §7retour là où tu étais\n§fRecharge §8→ §730 s")],
    "arise": [("arise2", "key",
               "§5§lECHOES\n§fKey §8→ §7ternary, near an echo\n§fEcho §8→ §7floats 6 s (12 s on sculk)\n§fTries §8→ §73 per echo",
               "§5§lÉCHOS\n§fTouche §8→ §7active 3, près d'un écho\n§fÉcho §8→ §7flotte 6 s (12 s sur du sculk)\n§fEssais §8→ §73 par écho")],
}
