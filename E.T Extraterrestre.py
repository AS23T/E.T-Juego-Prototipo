import pygame
import sys

# Inicializar Pygame
pygame.init()
WIDTH, HEIGHT = 320, 240
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("E.T. Prototipo")
clock = pygame.time.Clock()

# Colores
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
BROWN = (139, 69, 19)
WHITE = (255, 255, 255)

# E.T.
et_size = 16
et_x, et_y = 50, 50
et_speed = 2

# Pozo (rectángulo estático)
pit_rect = pygame.Rect(200, 100, 32, 32)

# Fuente
font = pygame.font.SysFont(None, 24)

# Estado del juego
in_pit = False

# Bucle principal
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Movimiento con teclas
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        et_x -= et_speed
    if keys[pygame.K_RIGHT]:
        et_x += et_speed
    if keys[pygame.K_UP]:
        et_y -= et_speed
    if keys[pygame.K_DOWN]:
        et_y += et_speed

    # Mantener dentro de los límites
    et_x = max(0, min(WIDTH - et_size, et_x))
    et_y = max(0, min(HEIGHT - et_size, et_y))

    et_rect = pygame.Rect(et_x, et_y, et_size, et_size)

    # Verificar colisión con el pozo
    in_pit = et_rect.colliderect(pit_rect)

    # Dibujar
    screen.fill(BLACK)
    pygame.draw.rect(screen, BROWN, pit_rect)  # Dibuja el pozo
    pygame.draw.rect(screen, GREEN, et_rect)   # Dibuja a E.T.

    # Mostrar estado
    status_text = "¡E.T. está en un pozo!" if in_pit else "E.T. está seguro"
    text_surf = font.render(status_text, True, WHITE)
    screen.blit(text_surf, (10, 10))

    pygame.display.flip()
    clock.tick(60)
