import pygame
from linalg import Vec2, rotation
from entities import Ship

pygame.init()

WIDTH, HEIGHT = 900, 700
BG_COLOR = (22, 23, 26)
GRID_COLOR = (55, 58, 70)
CROSS_COLOR = (230, 230, 235)
SHIP_COLOR = (225, 110, 150)
SCALE = 40


screen = pygame.display.set_mode((WIDTH, HEIGHT))


def to_screen(x, y):
    sx = WIDTH / 2 + x * SCALE
    sy = HEIGHT / 2 - y * SCALE
    return (sx, sy)

font = pygame.font.SysFont("menlo", 16)
ship = Ship(Vec2(0, 0), Vec2(0, 0))

dt = 0
clock = pygame.time.Clock()
running = True
while running:
    # 1) events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2) update
    keys = pygame.key.get_pressed()
    dx = keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]
    dy = keys[pygame.K_UP] - keys[pygame.K_DOWN]
    direction = Vec2(dx, dy)
    speed = 5
    if keys[pygame.K_SPACE]:
        speed = 15
    ship.vel = direction.normalize() * speed
    ship.update(dt)

    # 3) draw
    screen.fill(BG_COLOR)

    for i in range(-12, 13):
        start = to_screen(i, -10)
        end = to_screen(i, 10)
        pygame.draw.line(screen, GRID_COLOR, start, end)

    for j in range(-9, 10):
        start = to_screen(-12, j)
        end = to_screen(12, j)
        pygame.draw.line(screen, GRID_COLOR, start, end)

    pygame.draw.line(screen, CROSS_COLOR, to_screen(-0.3, 0), to_screen(0.3, 0), 2)
    pygame.draw.line(screen, CROSS_COLOR, to_screen(0, -0.3), to_screen(0, 0.3), 2)
    R = rotation(ship.angle)
    points = []
    for local in ship.shape:
        world = ship.pos + R * local
        points.append(to_screen(world.x, world.y))
    pygame.draw.polygon(screen, SHIP_COLOR, points, 2)
    
    text = f"v = ({ship.vel.x:.2f}, {ship.vel.y:.2f})   |v| = {ship.vel.norm():.2f}"
    surf = font.render(text, True, CROSS_COLOR)
    screen.blit(surf, (12, 12))
    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()