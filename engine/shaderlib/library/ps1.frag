#version 450

// @shader mesh
// @name "PS1 Style"
// @category "Stylized"
// @description "PlayStation-era surface: vertices wobble on a coarse screen grid, textures warp (affine mapping) and show hard texels, lights are per vertex. Pair it with the library:ps1_screen post pass."
// @lighting vertex none
// @require uv1 color
// @state blend=opaque
// @state[CUTOUT] shadows=off
// @state[SEMI_ADD] blend=one,one zwrite=off shadows=off
// @state[SEMI_SUBTRACT] blend=one,one blendop=revsub zwrite=off shadows=off
// @state[SEMI_AVERAGE] blend=alpha zwrite=off shadows=off
// @state[SEMI_QUARTER] blend=one,one zwrite=off shadows=off
// @property baseColor color (1, 1, 1, 1) "Base colour"
// @property tiling vector4 (1, 1, 0, 0) "Tiling (xy) and offset (zw)"
// @property snapWidth range(32, 1280) 320 "Vertex grid width"
// @property snapHeight range(24, 960) 240 "Vertex grid height"
// @property snapStrength range(0, 1) 1 "Vertex wobble"
// @property affine range(0, 1) 1 "Texture warping"
// @property texturePixels range(0, 512) 0 "Texture size limit (0: off)"
// @property textureLevels range(0, 64) 0 "Texture colour levels (0: off)"
// @texture u_baseTexture white "Base map"
// @feature VERTEX_COLOR "Vertex colour"
// @feature CUTOUT "Cut out transparent texels"
// @feature MODULATE_2X "Double brightness (mid grey is neutral)"
// @feature SEMI_ADD "Semi-transparency: add"
// @feature SEMI_SUBTRACT "Semi-transparency: subtract"
// @feature SEMI_AVERAGE "Semi-transparency: average"
// @feature SEMI_QUARTER "Semi-transparency: add a quarter"
// @depth

// The wobble is in library/ps1.glsl. Hard texels are read at mip 0 from the texel's centre,
// whatever the texture's import filter. Light units: includes/lights.glsl.

uniform u_fs_customParams {
    vec4 baseColor;
    vec4 tiling;
    float affine;
    float texturePixels;
    float textureLevels;
} customParams;

uniform texture2D u_baseTexture;
uniform sampler u_base_smp;

#include "includes/surface_uv.glsl"
SURFACE_UV_IN vec2 v_uv1;
in vec3 v_affine;
in vec4 v_color; // the instance colour, times the vertex colour with VERTEX_COLOR

#ifdef USE_VERTEX_LIGHTS
    in vec3 v_vertexLight;
#endif

out vec4 g_finalColor;

#include "includes/output.glsl"

void main() {
    vec2 uv = mix(v_uv1, v_affine.xy / v_affine.z, customParams.affine);
    uv = uv * customParams.tiling.xy + customParams.tiling.zw;
    vec2 size = vec2(textureSize(sampler2D(u_baseTexture, u_base_smp), 0));
    if (customParams.texturePixels >= 1.0)
        size = min(size, vec2(customParams.texturePixels));
    uv = (floor(uv * size) + 0.5) / size;
    vec4 texel = textureLod(sampler2D(u_baseTexture, u_base_smp), uv, 0.0);
    // the stored colour is what the console quantized: 32 levels is its 15-bit texture
    if (customParams.textureLevels >= 2.0) {
        float steps = floor(customParams.textureLevels) - 1.0;
        texel.rgb = floor(texel.rgb * steps + 0.5) / steps;
    }
    vec4 base = customParams.baseColor * sRGBToLinear(texel) * v_color;
    #ifdef MODULATE_2X
        base.rgb *= 2.0;
    #endif
    #ifdef CUTOUT
        if (base.a < 0.5)
            discard;
    #endif
    vec3 color = base.rgb;

    #ifdef USE_VERTEX_LIGHTS
        color *= v_vertexLight;
    #endif

    vec4 result = finalizeColor(vec4(color, base.a));
    // the console had no per-texel alpha: additive and subtractive texels fade by colour, here
    // scaled by the alpha; average is half of each (B/2 + F/2) wherever the texel is not clear
    #if defined(SEMI_ADD) || defined(SEMI_SUBTRACT)
        result.rgb *= base.a;
    #elif defined(SEMI_QUARTER)
        result.rgb *= base.a * 0.25; // B + F/4
    #elif defined(SEMI_AVERAGE)
        result.a = step(0.5, base.a) * 0.5;
    #endif
    g_finalColor = result;
}
