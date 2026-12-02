from utils.check_wall import _has_W_wall, _has_S_wall, _has_N_wall, _has_E_wall
from game.ghosts import RedGhost, OrangeGhost, PinkGhost, BlueGhost
from visualization.visual_data import ScreenLayout
from game.player import Player
import pygame
import random
from visualization.primitives import draw_line, draw_circle
from visualization.bitmap_font import draw_text


def draw_maze(
    screen: pygame.Surface,
    layout: ScreenLayout,
    maze: list[list[int]]
) -> None:
    """Draw the maze walls."""
    l = layout

    for row in range(l.row_len):
        for col in range(l.col_len):
            x = l.offset_x + l.cell_size * col
            y = l.offset_y + l.cell_size * row

            if _has_N_wall(maze[row][col]):
                draw_line(
                    screen,
                    int(x),
                    int(y),
                    int(x + l.cell_size),
                    int(y),
                    (0, 128, 0),
                    thickness=layout.line_size
                )

            if _has_S_wall(maze[row][col]):
                draw_line(
                    screen,
                    int(x),
                    int(y + l.cell_size),
                    int(x + l.cell_size),
                    int(y + l.cell_size),
                    (0, 128, 0),
                    thickness=layout.line_size
                )

            if _has_W_wall(maze[row][col]):
                draw_line(
                    screen,
                    int(x),
                    int(y),
                    int(x),
                    int(y + l.cell_size),
                    (0, 128, 0),
                    thickness=layout.line_size
                )

            if _has_E_wall(maze[row][col]):
                draw_line(
                    screen,
                    int(x + l.cell_size),
                    int(y),
                    int(x + l.cell_size),
                    int(y + l.cell_size),
                    (0, 128, 0),
                    thickness=layout.line_size
                )



def draw_score(
    screen: pygame.Surface,
    score: int,
) -> None:
    draw_text(
        screen,
        f"Score: {score}",
        20, 20,
        (255, 255, 255),
        scale=3
    )


def draw_lives(
    screen: pygame.Surface,
    layout: ScreenLayout,
    lives: int
) -> None:
    """Draw the remaining lives."""

    radius = int(layout.cell_size * 0.35)

    for i in range(lives):
        x = int(
            layout.cell_size
            + i * (radius * 2 + layout.cell_size / 3)
        )
        y = int(layout.screen_height - layout.cell_size)

        draw_circle(
            screen,
            x,
            y,
            radius,
            (255, 255, 0)
        )


def draw_ghosts(
    screen: pygame.Surface,
    ghosts: list[RedGhost, BlueGhost, PinkGhost, OrangeGhost],
    layout: ScreenLayout,
    player: Player,
    delta_time: int,
    frightened: bool
) -> None:
    red_ghost = ghosts[0]
    blue_ghost = ghosts[1]
    pink_ghost = ghosts[2]
    orange_ghost = ghosts[3]

    if red_ghost.frightened != frightened:
        for ghost in ghosts:
            ghost.frightened = frightened

    red_ghost.draw(
        screen,
        layout,
        player.col,
        player.row,
        delta_time
    )

    blue_ghost.draw(
        screen,
        layout,
        player.col + (player.col - red_ghost.col),
        player.row + (player.row - red_ghost.row),
        delta_time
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
        screen,
        layout,
        player.col + dx,
        player.row + dy,
        delta_time
    )

    distance = ((orange_ghost.col - player.col) ** 2 + (orange_ghost.row - player.row) ** 2) ** 0.5
    orange_ghost.draw(
        screen,
        layout,
        player.col if distance > 4 else random.choice((0, layout.col_len)),
        player.row if distance > 4 else random.choice((0, layout.row_len)),
        delta_time
    )

