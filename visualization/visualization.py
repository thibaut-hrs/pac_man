from visualization.draw import draw_maze, draw_score, draw_lives, draw_ghosts, draw_pause
from visualization.start_screens import (
    menu_screen, draw_lose, cheat_screen,
    instruction_screen, scores_screen
)
from visualization.visual_data import Images, ScreenLayout, CheatMode, States, Indexes
from utils.get_player_start import get_player_start
from get_data.parsing_config import BasicData
from get_data.parsing_scores import get_scores
from game.pacgums import PacgumManager
from game.score import ScoreManager
import pygame
import time
from visualization.primitives import scale_image
from visualization.bitmap_font import draw_text
from visualization.init import initialize_entities
from visualization.handle_events import (
    handle_cheat_events, handle_game_events, handle_menu_events,
    handle_pause_events
)
from visualization.assets import GameAssets

def main_visual(maze: list[list[int]], data: BasicData) -> None:
    pygame.init()
    layout = ScreenLayout(maze)
    images = Images()
    states = States()
    cheat = CheatMode()
    scores = get_scores()
    indexes = Indexes()

    player_start = get_player_start(maze)
    pacgums = PacgumManager(maze, player_start, ratio=0.7)
    score_manager = ScoreManager(
        data.points_per_pacgum,
        data.points_per_super_pacgum,
        data.points_per_ghost
    )
    
    frightened = False

    target_fps = 60
    target_frame_time = 1 / target_fps

    previous_frame_time = time.perf_counter()

    screen = pygame.display.set_mode((layout.screen_width, layout.screen_height))

    assets = GameAssets()

    player, ghosts = initialize_entities(maze, player_start, 3, assets)

    bg_image = scale_image(
        images.bg_image,
        layout.screen_width,
        layout.screen_height
    )

    maze_surface = pygame.Surface(
        (layout.screen_width, layout.screen_height),
        pygame.SRCALPHA
    )
    draw_maze(maze_surface, layout, maze)

    pygame.display.set_caption("Pac-man")
    while states.running:
        frame_start = time.perf_counter()

        delta_time = frame_start - previous_frame_time
        previous_frame_time = frame_start
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                states.running = False
                break
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    if states.current_state == states.menu:
                        states.running = False
                    indexes = Indexes()
                    states.current_state = states.menu
            elif states.current_state == states.menu:
                indexes.main_index, player, ghosts = handle_menu_events(
                    event,
                    indexes.main_index,
                    states, cheat, maze,
                    player_start,
                    assets
                )
            elif states.current_state == states.cheat:
                indexes.cheat_index = handle_cheat_events(event, indexes.cheat_index, cheat)
            elif states.current_state == states.game:
                handle_game_events(event, player, states)
            elif states.current_state == states.pause:
                indexes.pause_index = handle_pause_events(event, indexes.pause_index, states)


        if states.current_state != states.pause:
            screen.blit(bg_image, (0, 0))

        if states.current_state == states.menu:
            menu_screen(screen, layout, images, indexes.main_index)
        elif states.current_state == states.score:
            scores_screen(screen, layout, images, scores)
        elif states.current_state == states.cheat:
            cheat_screen(screen, layout, images, indexes.cheat_index, cheat)
        elif states.current_state == states.instruction:
            instruction_screen(screen, layout, images)
        elif states.current_state == states.pause:
            draw_pause(screen, layout, images, indexes.pause_index)
        elif states.current_state == states.game:
            screen.blit(maze_surface, (0, 0))
            player.update(maze, delta_time)
            # Check pacgum collection
            current_position = player.get_current_cell()
    
            collected = pacgums.collect(current_position)
    
            if collected is not None:
                score_manager.collect_pacgum(collected)
    
            if collected == "super":
                frightened = True
                for ghost in ghosts:
                    ghost.frightened = True
                    ghost.is_chasing = False
                frightened_start = time.perf_counter()
    
            if frightened and time.perf_counter() - frightened_start >= 7.0:
                frightened = False
        
            # Check collision with ghosts/restart game
            for ghost in ghosts:
                distance_to_ghost = ((ghost.x - player.x) ** 2 + (ghost.y - player.y) ** 2) ** 0.5
        
                if distance_to_ghost < 0.5:
                    if not ghost.frightened and ghost.is_chasing:
                        player.lives -= 1
                        frightened = False
                        player, ghosts = initialize_entities(maze, player_start, player.lives, assets)
                        break
                    else:
                        if not ghost.eaten:
                            score_manager.collect_ghost()
                        ghost.eaten = True
    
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
    
            if player.lives <= 0:
                states.current_state = states.lose

        elif states.current_state == states.lose:
            draw_lose(screen, layout, images)
            
        pygame.display.flip()

    elapsed_time = time.perf_counter() - frame_start
    remaining_time = target_frame_time - elapsed_time

    if remaining_time > 0:
        time.sleep(remaining_time)

    pygame.quit()
