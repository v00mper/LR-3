import math
import pygame
from OpenGL import GL


WIDTH, HEIGHT = 800, 600
PERIOD = 6.0
SEGMENTS = 64
APEX_Y = 0.80
BASE_RADIUS = 0.62
CONE_HEIGHT = 1.50


def draw_frame(elapsed):
    phase = math.tau * (elapsed % PERIOD) / PERIOD
    scale = (1 + math.cos(phase)) / 2
    radius = BASE_RADIUS * scale
    base_y = APEX_Y - CONE_HEIGHT * scale

    red = 0.58 + 0.37 * math.cos(phase)
    green = 0.58 + 0.37 * math.cos(phase - math.tau / 3)
    blue = 0.58 + 0.37 * math.cos(phase + math.tau / 3)

    ring = []
    for i in range(SEGMENTS + 1):
        angle = math.tau * i / SEGMENTS
        x = radius * math.cos(angle)
        z = radius * math.sin(angle)
        shade = 0.70 + 0.27 * math.cos(angle - 0.9)
        ring.append((x, z, shade))

    GL.glClear(GL.GL_COLOR_BUFFER_BIT | GL.GL_DEPTH_BUFFER_BIT)

    GL.glBegin(GL.GL_TRIANGLE_FAN)
    GL.glColor3f(red, green, blue)
    GL.glVertex3f(0, APEX_Y, 0)
    for x, z, shade in ring:
        GL.glColor3f(red * shade, green * shade, blue * shade)
        GL.glVertex3f(x, base_y, z)
    GL.glEnd()


def main():
    pygame.display.init()
    try:
        pygame.display.gl_set_attribute(pygame.GL_DEPTH_SIZE, 16)
        pygame.display.set_mode((WIDTH, HEIGHT), pygame.OPENGL | pygame.DOUBLEBUF)
        pygame.display.set_caption("ЛР № 3 | Превращение конуса | Esc — выход")

        GL.glClearColor(0.055, 0.075, 0.11, 1)
        GL.glEnable(GL.GL_DEPTH_TEST)
        GL.glMatrixMode(GL.GL_PROJECTION)
        GL.glLoadIdentity()
        aspect = WIDTH / HEIGHT
        GL.glOrtho(-aspect, aspect, -1, 1, -4, 4)
        GL.glRotatef(22, 1, 0, 0)

        clock = pygame.time.Clock()
        start = pygame.time.get_ticks()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    return

            elapsed = (pygame.time.get_ticks() - start) / 1000
            draw_frame(elapsed)
            pygame.display.flip()
            clock.tick(60)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
