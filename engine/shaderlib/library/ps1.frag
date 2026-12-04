#version 450

// @shader mesh
// @name "PS1 Style"
// @category "Stylized"
// @description "PlayStation-era surface: vertices wobble on a coarse screen grid, textures warp (affine mapping) and show hard texels, lights are per vertex. Pair it with the library:ps1_screen post pass."
// @lighting vertex none
// @require uv1 color
// @state blend=opaque
// @property baseColor color (1, 1, 1, 1) "Base colour"
// @property tiling vector4 (1, 1, 0, 0) "Tiling (xy) and offset (zw)"
// @property snapWidth range(32, 1280) 320 "Vertex grid width"
// @property snapHeight range(24, 960) 240 "Vertex grid height"
// @property snapStrength range(0, 1) 1 "Vertex wobble"
// @property affine range(0, 1) 1 "Texture warping"
// @texture u_baseTexture white "Base map"
// @feature VERTEX_COLOR "Vertex colour"
// @depth

// The wobble is in library/ps1.glsl. Hard texels are read at mip 0 from the texel's centre,
// whatever the texture's import filter. Light units: includes/lights.glsl.

uniform u_fs_customParams {
    vec4 baseColor;
    vec4 tiling;
    float affine;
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
    uv = (floor(uv * size) + 0.5) / size;
    vec4 base = customParams.baseColor * sRGBToLinear(textureLod(sampler2D(u_baseTexture, u_base_smp), uv, 0.0)) * v_color;
    vec3 color = base.rgb;

    #ifdef USE_VERTEX_LIGHTS
        color *= v_vertexLight;
    #endif

    g_finalColor = finalizeColor(vec4(color, base.a));
}
