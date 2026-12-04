#version 450

// Depth program of library:ps1: the same wobble as the colour pass (library/ps1.glsl).
#undef HAS_NORMALS
#undef HAS_UV_SET1
// (a lattice's vertex colour mask still reads the colour, includes/lattice.glsl)
#ifndef HAS_LATTICE
    #undef HAS_VERTEX_COLOR_VEC3
    #undef HAS_VERTEX_COLOR_VEC4
#endif
#undef SURFACE_COLOR

#define SURFACE_CLIP_POSITION
#include "includes/surface_depth_vs.glsl"
#include "library/ps1.glsl"

vec4 surfaceClipPosition(vec4 clip){
    return ps1Snap(clip);
}
