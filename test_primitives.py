
import pygame
from visualization.primitives import draw_line


pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Line test")

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

screen.fill(BLACK)

# Horizontal line
draw_line(screen, 50, 100, 350, 100, WHITE)

# Vertical line
draw_line(screen, 400, 50, 400, 350, RED)

# Diagonal lines
draw_line(screen, 50, 150, 350, 450, GREEN)
draw_line(screen, 350, 150, 50, 450, BLUE)

# Steep and shallow lines
draw_line(screen, 500, 50, 550, 450, YELLOW)
draw_line(screen, 600, 100, 750, 150, WHITE)

# Reverse direction
draw_line(screen, 750, 500, 500, 400, RED)

pygame.display.flip()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
