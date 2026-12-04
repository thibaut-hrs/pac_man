from game.ghosts import RedGhost, OrangeGhost, PinkGhost, BlueGhost, Ghost
from visualization.draw import draw_maze, draw_score, draw_lives, draw_ghosts
from visualization.visual_data import Design, ScreenLayout
from utils.get_player_start import get_player_start
from get_data.parsing_config import BasicData
from game.pacgums import PacgumManager
from game.score import ScoreManager
from game.player import Player
import pygame
import time
from visualization.primitives import scale_image
from visualization.bitmap_font import draw_text


def initialize_entities(
    maze: list[list[int]],
    player_start: tuple[int, int],
    lives: int
) -> tuple[Player, list[Ghost]]:
    player = Player(player_start, lives)
    ghosts = [
        RedGhost(maze),
        BlueGhost(maze),
        PinkGhost(maze),
        OrangeGhost(maze)
    ]
    return player, ghosts

def main_visual(maze: list[list[int]], data: BasicData) -> None:
    pygame.init()
    layout = ScreenLayout(maze)
    design = Design()

    player_start = get_player_start(maze)
    pacgums = PacgumManager(maze, player_start, ratio=0.7)
    score_manager = ScoreManager(
        data.points_per_pacgum,
        data.points_per_super_pacgum,
        data.points_per_ghost
    )
    player, ghosts = initialize_entities(maze, player_start, 3)
    
    frightened = False

    target_fps = 60
    target_frame_time = 1 / target_fps

    previous_frame_time = time.perf_counter()

    screen = pygame.display.set_mode((layout.screen_width, layout.screen_height))
    bg_image = scale_image(
        design.bg_image,
        layout.screen_width,
        layout.screen_height
    )
    pygame.display.set_caption("Pac-man")
    running = True

    maze_surface = pygame.Surface(
        (layout.screen_width, layout.screen_height),
        pygame.SRCALPHA
    )
    draw_maze(maze_surface, layout, maze)

    while running:
        frame_start = time.perf_counter()

        delta_time = frame_start - previous_frame_time
        previous_frame_time = frame_start
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            player.handle_input(event)

        player.update(maze, delta_time)

        # Check pacgum collection
        current_position = player.get_current_cell()

        collected = pacgums.collect(current_position)

        if collected is not None:
            score_manager.collect_pacgum(collected)

        if collected == "super":
            frightened = True
            frightened_start = time.perf_counter()

        if frightened and time.perf_counter() - frightened_start >= 7.0:
            frightened = False
    
        # Check collision with ghosts/restart game
        for ghost in ghosts:
            distance_to_ghost = ((ghost.x - player.x) ** 2 + (ghost.y - player.y) ** 2) ** 0.5
    
            if distance_to_ghost < 0.5:
                if not frightened:
                    player.lives -= 1
                    player, ghosts = initialize_entities(maze, player_start, player.lives)
                    break
                else:
                    if not ghost.eaten:
                        score_manager.collect_ghost()
                    ghost.eaten = True

        screen.blit(bg_image, (0, 0))
        screen.blit(maze_surface, (0, 0))

        pacgums.draw(
            screen,
            layout.cell_size,
            layout.offset_x,
            layout.offset_y,
        )

        player.draw(
            screen,
            layout.cell_size,
            layout.offset_x,
            layout.offset_y,
        )

        draw_score(
            screen,
            score_manager.score,
        )

        draw_ghosts(
            screen,
            ghosts,
            layout,
            player,
            delta_time,
            frightened
        )

        draw_lives(
            screen,
            layout,
            player.lives
        )

        if player.lives <= 0: # To change
            running = False
            print("You lost")
        
        pygame.display.flip()

    elapsed_time = time.perf_counter() - frame_start
    remaining_time = target_frame_time - elapsed_time

    if remaining_time > 0:
        time.sleep(remaining_time)

    pygame.quit()
