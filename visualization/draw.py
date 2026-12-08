from utils.check_wall import _has_W_wall, _has_S_wall, _has_N_wall, _has_E_wall
from game.ghosts import RedGhost, OrangeGhost, PinkGhost, BlueGhost
from visualization.visual_data import ScreenLayout, Images
from game.player import Player
import pygame
import random
from visualization.primitives import draw_line, draw_circle, scale_image
from visualization.bitmap_font import draw_text
import math
import time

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


def draw_timer(
    screen: pygame.Surface,
    timer: int,
) -> None:
    draw_text(
        screen,
        f"Timer: {timer}",
        20, 50,
        (255, 255, 255),
        scale=3
    )


def draw_level(
    screen: pygame.Surface,
    level: int,
    layout: ScreenLayout,
) -> None:
    draw_text(
        screen,
        f"Level: {level}",
        layout.screen_width - 200, 20,
        (255, 255, 255),
        scale=3
    )


def draw_lives(
    screen: pygame.Surface,
    layout: ScreenLayout,
    images: Images,
    lives: float,
    start_lives: float,
) -> None:
    """Draw the remaining lives, including half hearts."""

    size = int(layout.cell_size * 0.85)

    max_hearts = math.ceil(max(start_lives, lives))

    for i in range(max_hearts):
        x = int(
            layout.cell_size
            + i * (size * 0.6 + layout.cell_size / 3)
        )

        float_offset = math.sin(time.perf_counter() * 7 + i * 2) * 5
        y = int(layout.screen_height - layout.cell_size + float_offset)

        if lives >= i + 1:
            heart_image = images.heart
        elif lives >= i + 0.5:
            heart_image = images.half_heart
        else:
            heart_image = images.empty_heart

        heart = scale_image(heart_image, size, size)
        screen.blit(heart, (x, y))


def draw_ghosts(
    screen: pygame.Surface,
    ghosts: list[RedGhost, BlueGhost, PinkGhost, OrangeGhost],
    layout: ScreenLayout,
    player: Player,
    delta_time: float,
    frightened: bool,
    freeze: bool
) -> None:
    red_ghost = ghosts[0]
    blue_ghost = ghosts[1]
    pink_ghost = ghosts[2]
    orange_ghost = ghosts[3]

    if not frightened:
        for ghost in ghosts:
            ghost.frightened = frightened

    if not freeze:
        # Red Ghost: targets the player
        red_ghost.update(
            player.col,
            player.row,
            delta_time
        )
    
        # Blue Ghost: targets a position based on Red Ghost
        blue_ghost.update(
            player.col + (player.col - red_ghost.col),
            player.row + (player.row - red_ghost.row),
            delta_time
        )
    
        # Pink Ghost: targets a position ahead of the player
        dx, dy = 0, 0
    
        if player.direction == "UP":
            dy = -4
        elif player.direction == "DOWN":
            dy = 4
        elif player.direction == "LEFT":
            dx = -4
        elif player.direction == "RIGHT":
            dx = 4
    
        pink_ghost.update(
            player.col + dx,
            player.row + dy,
            delta_time
        )
    
        # Orange Ghost: targets the player or a random corner
        distance = (
            (orange_ghost.col - player.col) ** 2
            + (orange_ghost.row - player.row) ** 2
        ) ** 0.5
    
        orange_ghost.update(
            player.col if distance > 4 else random.choice((0, layout.col_len)),
            player.row if distance > 4 else random.choice((0, layout.row_len)),
            delta_time
        )

    # Draw all ghosts after updating their states
    for ghost in ghosts:
        ghost.draw(screen, layout)


def draw_title(screen: pygame.Surface, layout: ScreenLayout, images: Images) -> None:
    title_img = scale_image(
        images.title_img, int(layout.screen_width / 3), int(layout.screen_height / 6)
    )
    screen.blit(
        title_img,
        (
            layout.screen_width / 2 - layout.screen_width / 6,
            layout.screen_height / 2 - 350,
        ),
    )

def draw_rectangle(screen: pygame.Surface, layout: ScreenLayout) -> int:
    box_width = int(layout.screen_width * 0.40)
    box_height = 220
    box_x = int((layout.screen_width - box_width) // 2)
    box_y = int((layout.screen_height - box_height) // 2)

    for y in range(box_y, box_y + box_height):
        draw_line(screen, box_x, y, box_x + box_width - 1, y, (15, 15, 35), thickness=1)

    draw_line(screen, box_x, box_y, box_x + box_width - 1, box_y, (0, 170, 255), thickness=3)
    draw_line(screen, box_x, box_y + box_height - 1, box_x + box_width - 1, box_y + box_height - 1, (0, 170, 255), thickness=3)
    draw_line(screen, box_x, box_y, box_x, box_y + box_height - 1, (0, 170, 255), thickness=3)
    draw_line(screen, box_x + box_width - 1, box_y, box_x + box_width - 1, box_y + box_height - 1, (0, 170, 255), thickness=3)
    return box_y

def draw_pause(
    screen: pygame.Surface,
    layout: ScreenLayout,
    images: Images,
    index: int
) -> None:
    draw_title(screen, layout, images)

    box_y = draw_rectangle(screen, layout)

    options = ["Resume the game", "Main menu"]
    center_x = int(layout.screen_width / 2)
    
    col_name_x = center_x - 110  

    start_y = box_y + 65
    spacing = 60

    selected_y = start_y
    for i, option in enumerate(options):
        is_selected = i == index

        color = (0, 170, 255) if is_selected else (255, 255, 255)
        size = 3 if is_selected else 2
        row_y = start_y + (i * spacing)

        draw_text(screen, option, col_name_x, row_y, color, size)

        if is_selected:
            selected_y = row_y

    pacman_img = scale_image(images.mini_pacman_img, 24, 24)
    screen.blit(
        pacman_img,
        (
            col_name_x - 35,
            selected_y,
        ),
    )


def draw_nextlevel_screen(
    screen: pygame.Surface,
    layout: ScreenLayout,
    images: Images
) -> None:
    draw_title(screen, layout, images)

    box_y = draw_rectangle(screen, layout)

    center_x = int(layout.screen_width / 2)

    start_y = box_y + 65
    spacing = 60

    text = "CONGRATULATIONS, YOU PASSED THIS LEVEL!"
    small_text = "Press ENTER to continue"

    text_x = int(center_x - len(text) * 9)
    small_text_x = int(center_x - len(small_text) * 6)

    draw_text(screen, text, text_x, start_y, (0, 170, 255), 3)
    draw_text(screen, small_text, small_text_x, start_y + spacing, (255, 255, 255), 2)