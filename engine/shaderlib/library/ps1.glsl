// The vertex wobble of library:ps1, shared by its colour (ps1.vert) and depth (ps1_depth.vert)
// programs so both passes cover the same pixels. Include after the surface include.

uniform u_vs_customParams {
    float snapWidth;
    float snapHeight;
    float snapStrength;
} customParams;

// The PlayStation's rasteriser took whole screen pixels: each vertex jumps to the nearest
// point of a coarse screen grid. A vertex behind the camera is left alone.
vec4 ps1Snap(vec4 clip){
    if (clip.w <= 0.0)
        return clip;
    vec2 grid = max(vec2(customParams.snapWidth, customParams.snapHeight), vec2(2.0)) * 0.5;
    vec2 snapped = floor(clip.xy / clip.w * grid + 0.5) / grid * clip.w;
    return vec4(mix(clip.xy, snapped, customParams.snapStrength), clip.zw);
}
