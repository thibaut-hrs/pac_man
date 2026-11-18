from utils.check_wall import _has_W_wall, _has_S_wall, _has_N_wall, _has_E_wall
from visualization.visual_data import ScreenLayout
import pygame

def draw_maze(screen: pygame.Surface, layout: ScreenLayout, maze: list[list[int]]) -> None:
    l = layout
    for row in range(l.row_len):
        for col in range(l.col_len):
            x = ((l.screen_width - l.cell_size * l.col_len) / 2) + l.cell_size * col
            y = ((l.screen_height - l.cell_size * l.row_len) / 2) + l.cell_size * row

            if _has_N_wall(maze[row][col]):
                pygame.draw.line(
                        screen, 
                        "green", 
                        (x, y), 
                        (x + l.cell_size, y), 
                        l.line_size
                    )

            if _has_S_wall(maze[row][col]):
                pygame.draw.line(
                        screen,
                        "green",
                        (x, y + l.cell_size),
                        (x + l.cell_size, y + l.cell_size),
                        l.line_size
                    )

            if _has_W_wall(maze[row][col]):
                pygame.draw.line(
                        screen,
                        "green",
                        (x, y),
                        (x, y + l.cell_size),
                        l.line_size
                    )

            if _has_E_wall(maze[row][col]):
                pygame.draw.line(
                        screen,
                        "green",
                        (x + l.cell_size, y),
                        (x + l.cell_size, y + l.cell_size),
                        l.line_size
                    )


def draw_score(
    screen: pygame.Surface,
    font: pygame.font.Font,
    score: int,
) -> None:
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (20, 20))


def draw_lives(
    screen: pygame.Surface,
    layout: ScreenLayout,
    lives: int
) -> None:
    radius = int(layout.cell_size * 0.35)

    for i in range(lives):
        x = layout.cell_size + i * (radius * 2 + layout.cell_size / 3)
        y = layout.screen_height - layout.cell_size
        
        pygame.draw.circle(
            screen,
            (255, 255, 0),
            (x, y),
            radius
        )
