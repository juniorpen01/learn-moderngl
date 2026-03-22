#version 330 core

layout (location = 0) in vec2 a_pos;
layout (location = 1) in vec2 a_tex_coord;

out vec2 v_tex_coord;

void main() {
    mat2 mat = mat2(1.0);
    float angle = radians(10.0);
    mat2 rot = mat2(
        cos(angle), sin(angle), -sin(angle), cos(angle)
    );
    gl_Position = vec4(rot * mat * a_pos, 0.0, 1.0);
    v_tex_coord = a_tex_coord;
}