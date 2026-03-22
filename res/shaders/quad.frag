#version 330 core

uniform float u_time;
uniform sampler2D u_tex;

in vec2 v_tex_coord;

out vec4 frag_color;

void main() {
    frag_color = texture(u_tex, v_tex_coord);
    frag_color.g = (sin(u_time * 2) + 1) / 2
    // 1 - 2 * abs(u_time - 0.25 - floor(u_time + 0.25)) // (sin(u_time * 2) + 1) / 2
    ;
}