#version 450

// library:ps1: the shared vertex path with the screen-grid wobble (library/ps1.glsl) and the
// inputs of affine texture mapping. The vertex colour reaches v_color only with VERTEX_COLOR
// (the instance colour always).
#ifndef VERTEX_COLOR
    #define SURFACE_NO_VERTEX_COLOR
#endif

#define SURFACE_CLIP_POSITION
#include "includes/surface_vs.glsl"
#include "library/ps1.glsl"

// uv * w and w: their quotient in the fragment stage is the UV interpolated linearly in screen
// space (GLSL ES 3.00 has no `noperspective`)
out vec3 v_affine;

vec4 surfaceClipPosition(vec4 clip){
    #ifdef SURFACE_UV1
        v_affine = vec3(v_uv1 * clip.w, clip.w);
    #else
        v_affine = vec3(0.0, 0.0, 1.0);
    #endif
    return ps1Snap(clip);
}
