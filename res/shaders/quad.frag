#version 330 core

uniform float u_time;
uniform sampler2D u_tex;

in vec2 v_tex_coord;

out vec4 frag_color;

void main() {
    frag_color = texture(u_tex, v_tex_coord + vec2(sin(v_tex_coord.y * 3 + u_time * 2) * 0.25, 0.0));
    frag_color.g = (sin(u_time * 2) + 1) / 2
    // 1 - 2 * abs(u_time - 0.25 - floor(u_time + 0.25)) // (sin(u_time * 2) + 1) / 2
    ;
}