
import pygame
from visualization.primitives import draw_circle


pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Circle test")

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

screen.fill(BLACK)

# Large circle
draw_circle(screen, 200, 200, 80, RED)

# Small circle
draw_circle(screen, 400, 200, 20, GREEN)

# Different radius
draw_circle(screen, 600, 200, 50, BLUE)

# Small Pac-Man sized circle
draw_circle(screen, 200, 400, 15, YELLOW)

# Circle touching the window boundary
draw_circle(screen, 0, 0, 40, WHITE)

# Circle with radius 0
draw_circle(screen, 400, 400, 0, WHITE)

pygame.display.flip()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
