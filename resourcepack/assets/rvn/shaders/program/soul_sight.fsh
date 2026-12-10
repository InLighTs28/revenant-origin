#version 150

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
