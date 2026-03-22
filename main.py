import pygame
from array import array
import moderngl


def main():
    # pygame
    pygame.init()
    _screen = pygame.display.set_mode((800, 600), pygame.OPENGL | pygame.DOUBLEBUF)

    display = pygame.Surface((800, 600))

    clock = pygame.time.Clock()

    ctx = moderngl.create_context()

    img = pygame.image.load("res/war.jpg")
    img_scaled = pygame.transform.scale_by(img, 0.5)
    _img_scaled_flipped = pygame.transform.flip(img_scaled, False, True)

    quad_buffer = ctx.buffer(
        array(
            "f",
            [
                # pos (x, y), uv (x, y)
                # fmt: off
                1, 1, 1, 0,   # Q1
                -1, 1, 0, 0,  # Q2
                1, -1, 1, 1,   # Q4
                -1, -1, 0, 1,
                # Q3
            ],
        )
    )

    with open("res/shaders/quad.vert") as f:
        vert_shader_source = f.read()

    with open("res/shaders/quad.frag") as f:
        frag_shader_source = f.read()

    program = ctx.program(vert_shader_source, frag_shader_source)

    vao = ctx.vertex_array(  # type: ignore
        program, [(quad_buffer, "2f 2f", "a_pos", "a_tex_coord")]
    )  # WARN: 2f 2f

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()

        display.fill(pygame.Color("cyan"))

        display.blit(img, pygame.mouse.get_pos())

        tex = ctx.texture(
            display.get_size(), 4, display.get_buffer()
        )  # swap img_scaled to display
        tex.filter = (moderngl.LINEAR, moderngl.LINEAR)
        tex.swizzle = "BGRA"
        tex.use()

        program["u_tex"] = 0

        program["u_time"] = pygame.time.get_ticks() / 1000
        # print(program["u_time"])

        vao.render(moderngl.TRIANGLE_STRIP)

        pygame.display.flip()

        tex.release()

        clock.tick(60)

    print("Hello from learn-moderngl!")


if __name__ == "__main__":
    main()
