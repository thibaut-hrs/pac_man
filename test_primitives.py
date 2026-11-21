
import pygame
from visualization.primitives import draw_pixel


pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pixel test")

draw_pixel(screen, 400, 300, (255, 255, 0))

pygame.display.flip()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
