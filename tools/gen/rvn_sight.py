# ===========================================================================
# 4 nonies. La Vue des âmes (exécuté DANS rvn_build.py, après rvn_bound.py)
# ===========================================================================
# Pas d'effet Vision nocturne ni de Surbrillance : un rendu à lui, visible de lui seul.
#  - dans le noir (luminosité < 0,3), un filtre d'écran maison (post-shader rvn:soul_sight) relève
#    les ombres en bleu-gris froid, garde un peu de couleur et assombrit les bords ;
#  - une lueur douce relève l'éclairage (apoli:night_vision : seulement l'éclairage, aucun effet, aucune icône) ;
#  - les âmes : chaque être vivant à 20 blocs ou moins est cerné d'un contour bleu d'âme, à travers les murs,
#    pour lui seul (apoli:entity_glow, côté client) ;
#  - F4 (le bouton « shader » de Minecraft) coupe et rallume le filtre.
DARK = {"type": "apoli:resource", "resource": f"{NS}:sight_on", "comparison": ">=", "compare_to": 1}
power("sight", {
    "type": "apoli:multiple",
    "name": T("rvn.power.sight.name", "§3Soul Sight", "§3Vue des âmes"),
    "description": dict(T("rvn.power.sight.desc",
        "In the dark, the world turns to cold grey, and every living soul burns blue through the walls around you.",
        "Dans le noir, le monde vire au gris froid, et chaque âme vivante brûle en bleu à travers les murs autour de toi."), color=BONE),
    "badges": [badge("rvn.badge.sight",
        "§3§lSOUL SIGHT\n§fIn the dark §8→ §7your own vision, cold and clear\n§fSouls §8→ §7living beings within 20 blocks, through walls\n§fOnly you §8→ §7see it\n§fF4 §8→ §7turns the filter off and on",
        "§3§lVUE DES ÂMES\n§fDans le noir §8→ §7ta propre vision, froide et nette\n§fLes âmes §8→ §7les êtres vivants à 20 blocs, à travers les murs\n§fToi seul §8→ §7les vois\n§fF4 §8→ §7coupe et rallume le filtre", "info")],
    "on": {"type": "apoli:resource", "min": 0, "max": 1, "start_value": 0, "hud_render": {"should_render": False}},
    "filter": {"type": "apoli:shader", "shader": f"{NS}:shaders/post/soul_sight.json", "toggleable": True, "condition": DARK},
    "lift": {"type": "apoli:night_vision", "strength": 0.55, "condition": DARK},
    "souls": {"type": "apoli:entity_glow", "use_teams": False, "red": 0.35, "green": 0.95, "blue": 0.9,
              "entity_condition": {"type": "apoli:living"},
              "bientity_condition": {"type": "apoli:distance", "comparison": "<=", "compare_to": 20}},
})

wjson(f"assets/{NS}/shaders/post/soul_sight.json", {
    "targets": ["swap"],
    "passes": [{"name": f"{NS}:soul_sight", "intarget": "minecraft:main", "outtarget": "swap"},
               {"name": "blit", "intarget": "swap", "outtarget": "minecraft:main"}]}, root=RP)
wjson(f"assets/{NS}/shaders/program/soul_sight.json", {
    "blend": {"func": "add", "srcrgb": "one", "dstrgb": "zero"},
    "vertex": "sobel", "fragment": f"{NS}:soul_sight",
    "attributes": ["Position"],
    "samplers": [{"name": "DiffuseSampler"}],
    "uniforms": [{"name": "ProjMat", "type": "matrix4x4", "count": 16, "values": [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0]},
                 {"name": "InSize", "type": "float", "count": 2, "values": [1.0, 1.0]},
                 {"name": "OutSize", "type": "float", "count": 2, "values": [1.0, 1.0]},
                 {"name": "Time", "type": "float", "count": 1, "values": [0.0]}]}, root=RP)
_fsh = os.path.join(RP, "assets", NS, "shaders", "program", "soul_sight.fsh")
with open(_fsh, "w", encoding="utf-8", newline="\n") as _f:
    _f.write("""#version 150

uniform sampler2D DiffuseSampler;
uniform float Time;

in vec2 texCoord;
out vec4 fragColor;

void main() {
    vec3 c = texture(DiffuseSampler, texCoord).rgb;
    float l = dot(c, vec3(0.299, 0.587, 0.114));
    float lift = pow(l, 0.6);
    vec3 cold = vec3(lift) * vec3(0.62, 0.80, 0.95);
    vec3 keep = c * (lift / max(l, 0.02));
    vec3 o = mix(cold, keep, 0.30);
    float d = length(texCoord - vec2(0.5));
    float vig = smoothstep(0.80, 0.30, d);
    float pulse = 0.5 + 0.5 * sin(Time * 6.2831853);
    o = o * mix(0.55, 1.0, vig) + vec3(0.18, 0.55, 0.55) * (1.0 - vig) * (0.05 + 0.03 * pulse);
    fragColor = vec4(o, 1.0);
}
""")
