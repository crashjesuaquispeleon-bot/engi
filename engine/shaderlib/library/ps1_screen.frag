#version 450

// @shader postprocess
// @name "PS1 Screen"
// @category "Post-processing"
// @description "PlayStation-era picture: low resolution with hard pixels and 15-bit colour (32 levels per channel) with the console's 4x4 dither."
// @property lines range(120, 720) 240 "Vertical resolution"
// @property columns range(0, 640) 0 "Horizontal resolution (0: from the aspect)"
// @property dither range(0, 1) 1 "Dither"
// @property barsX range(0, 0.25) 0 "Side borders"
// @property barsY range(0, 0.25) 0 "Top and bottom borders"

// Each low-resolution pixel reads the source once, at its centre. The dither offsets (in
// steps of 1/255) are added before the colour is cut to 5 bits. Display colour in and out.

precision highp float;
precision highp int;

in vec2 v_texcoord;
out vec4 frag_color;

uniform texture2D u_sceneColorTexture;
uniform sampler u_sceneColor_smp;

uniform u_fs_postParams {
    vec4 resolution; // engine-written: xy output size, zw 1 / size
    float lines;
    float columns;
    float dither;
    float barsX;
    float barsY;
} postParams;

const mediump float offsets[16] = float[16](-4.0, 0.0, -3.0, 1.0, 2.0, -2.0, 3.0, -1.0,
                                            -3.0, 1.0, -4.0, 0.0, 3.0, -1.0, 2.0, -2.0);

void main(){
    float height = min(max(postParams.lines, 1.0), postParams.resolution.y);
    // the console's modes were 256, 320, 368, 512 and 640 wide over the same picture
    float width = postParams.columns >= 1.0 ? min(postParams.columns, postParams.resolution.x)
        : floor(height * postParams.resolution.x * postParams.resolution.w + 0.5);
    vec2 size = vec2(width, height);
    vec2 cell = floor(v_texcoord * size);
    vec3 color = texture(sampler2D(u_sceneColorTexture, u_sceneColor_smp), (cell + 0.5) / size).rgb;

    ivec2 pixel = ivec2(mod(cell, 4.0));
    float offset = offsets[pixel.y * 4 + pixel.x] * postParams.dither;
    color = floor(clamp(color * 255.0 + offset, 0.0, 255.0) / 8.0) / 31.0;

    // black borders of an NTSC picture, each a fraction of the output
    vec2 edge = min(v_texcoord, 1.0 - v_texcoord);
    if (edge.x < postParams.barsX || edge.y < postParams.barsY)
        color = vec3(0.0);

    frag_color = vec4(color, 1.0);
}
