from utils.check_wall import _has_W_wall, _has_S_wall, _has_N_wall, _has_E_wall
from game.ghosts import RedGhost, OrangeGhost, PinkGhost, BlueGhost
from visualization.visual_data import ScreenLayout, Design
from game.player import Player
import pygame
import random

def draw_title(screen: pygame.Surface, layout: ScreenLayout, design: Design) -> None:
    title_img = pygame.transform.scale(
        design.title_img, (int(layout.screen_width / 3), int(layout.screen_height / 6))
    )
    screen.blit(
        title_img,
        (
            layout.screen_width / 2 - layout.screen_width / 6,
            layout.screen_height / 2 - 350,
        ),
    )


def draw_maze(
    screen: pygame.Surface, layout: ScreenLayout, maze: list[list[int]]
) -> None:
    l = layout
    for row in range(l.row_len):
        for col in range(l.col_len):
            x = ((l.screen_width - l.cell_size * l.col_len) / 2) + l.cell_size * col
            y = ((l.screen_height - l.cell_size * l.row_len) / 2) + l.cell_size * row

            if _has_N_wall(maze[row][col]):
                pygame.draw.line(
                    screen, "green", (x, y), (x + l.cell_size, y), l.line_size
                )

            if _has_S_wall(maze[row][col]):
                pygame.draw.line(
                    screen,
                    "green",
                    (x, y + l.cell_size),
                    (x + l.cell_size, y + l.cell_size),
                    l.line_size,
                )

            if _has_W_wall(maze[row][col]):
                pygame.draw.line(
                    screen, "green", (x, y), (x, y + l.cell_size), l.line_size
                )

            if _has_E_wall(maze[row][col]):
                pygame.draw.line(
                    screen,
                    "green",
                    (x + l.cell_size, y),
                    (x + l.cell_size, y + l.cell_size),
                    l.line_size,
                )


def draw_score(
    screen: pygame.Surface,
    font: pygame.font.Font,
    score: int,
) -> None:
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (20, 20))


def draw_lives(screen: pygame.Surface, layout: ScreenLayout, lives: int) -> None:
    radius = int(layout.cell_size * 0.35)

    for i in range(lives):
        x = layout.cell_size + i * (radius * 2 + layout.cell_size / 3)
        y = layout.screen_height - layout.cell_size

        pygame.draw.circle(screen, (255, 255, 0), (x, y), radius)


def draw_ghosts(
    screen: pygame.Surface,
    ghosts: list[RedGhost, BlueGhost, PinkGhost, OrangeGhost],
    layout: ScreenLayout,
    player: Player,
    delta_time: int,
    frightened: bool,
    freeze: bool,
) -> None:
    red_ghost = ghosts[0]
    blue_ghost = ghosts[1]
    pink_ghost = ghosts[2]
    orange_ghost = ghosts[3]

    if red_ghost.frightened != frightened:
        for ghost in ghosts:
            ghost.frightened = frightened

    red_ghost.draw(screen, layout, player.col, player.row, delta_time, freeze)

    blue_ghost.draw(
        screen,
        layout,
        player.col + (player.col - red_ghost.col),
        player.row + (player.row - red_ghost.row),
        delta_time,
        freeze,
    )

    dx, dy = 0, 0
    if player.direction == "UP":
        dy = -4
    elif player.direction == "DOWN":
        dy = 4
    elif player.direction == "LEFT":
        dx = -4
    elif player.direction == "RIGHT":
        dx = 4

    pink_ghost.draw(
        screen, layout, player.col + dx, player.row + dy, delta_time, freeze
    )

    distance = (
        (orange_ghost.col - player.col) ** 2 + (orange_ghost.row - player.row) ** 2
    ) ** 0.5
    orange_ghost.draw(
        screen,
        layout,
        player.col if distance > 4 else random.choice((0, layout.col_len)),
        player.row if distance > 4 else random.choice((0, layout.row_len)),
        delta_time,
        freeze,
    )


def draw_pause(
    screen: pygame.Surface,
    layout: ScreenLayout,
    design: Design,
    index: int
) -> None:
    draw_title(screen, layout, design)

    box_width = int(layout.screen_width * 0.40)
    box_height = 220
    box_x = (layout.screen_width - box_width) // 2
    box_y = (layout.screen_height - box_height) // 2

    pygame.draw.rect(screen, (15, 15, 35), (box_x, box_y, box_width, box_height), border_radius=12)
    pygame.draw.rect(screen, (0, 170, 255), (box_x, box_y, box_width, box_height), 3, border_radius=12)

    options = ["Resume the game", "Return to the main menu"]
    center_x = layout.screen_width / 2
    
    col_name_x = center_x - 110  

    start_y = box_y + 65
    spacing = 60

    selected_y = start_y
    for i, option in enumerate(options):
        is_selected = i == index

        color = (0, 170, 255) if is_selected else (255, 255, 255)
        size = design.font_30 if is_selected else design.font_24
        name_surf = size.render(option, True, color)

        row_y = start_y + (i * spacing)

        screen.blit(name_surf, (col_name_x, row_y))

        if is_selected:
            selected_y = row_y

    pacman_img = pygame.transform.scale(design.mini_pacman_img, (24, 24))
    screen.blit(
        pacman_img,
        (
            col_name_x - 35,
            selected_y,
        ),
    )