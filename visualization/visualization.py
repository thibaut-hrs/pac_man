from game.ghosts import RedGhost, OrangeGhost, PinkGhost, BlueGhost, Ghost
from visualization.draw import (
    draw_maze,
    draw_score,
    draw_lives,
    draw_ghosts,
    draw_pause
)
from visualization.start_menu import(
    draw_menu,
    draw_lose,
    draw_cheat,
    draw_instruction,
    draw_scores
)
from visualization.visual_data import Design, ScreenLayout, CheatMode
from utils.get_player_start import get_player_start
from get_data.parsing_config import BasicData
from get_data.parsing_scores import get_scores
from game.pacgums import PacgumManager
from game.score import ScoreManager
from dataclasses import dataclass
from game.player import Player
import pygame

@dataclass
class States:
    menu: str = "menu"
    score: str = "score"
    cheat: str = "cheat"
    instruction: str = "instruction"
    game: str = "game"
    lose: str = "lose"
    pause: str = "pause"
    current_state: str = "menu"
    running: bool = True


def initialize_entities(
    maze: list[list[int]], player_start: tuple[int, int], lives: int, speed: float
) -> tuple[Player, list[Ghost]]:
    player = Player(player_start, lives, speed)
    ghosts = [RedGhost(maze), BlueGhost(maze), PinkGhost(maze), OrangeGhost(maze)]
    return player, ghosts


def main_visual(maze: list[list[int]], data: BasicData) -> None:
    pygame.init()
    layout = ScreenLayout(maze)
    design = Design()
    states = States()
    cheat = CheatMode()
    scores = get_scores()
    index = 0
    cheat_index = 0
    pause_index = 0
    cheat_attrs = ["invincibility", "level_skip", "ghost_freeze", "extra_live", "increased_speed"]
    main_screens = ["start", states.score, states.cheat, states.instruction]

    player_start = get_player_start(maze)
    pacgums = PacgumManager(maze, player_start, ratio=0.7)
    score_manager = ScoreManager(
        data.points_per_pacgum, data.points_per_super_pacgum, data.points_per_ghost
    )

    frightened = False

    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((layout.screen_width, layout.screen_height))
    pygame.display.set_caption("Pac-man")
    while states.running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                states.running = False
                break
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    if states.current_state == states.menu:
                        states.running = False
                    index = 0
                    states.current_state = states.menu
            elif states.current_state == states.menu:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
                    index = (index - 1) % 4
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
                    index = (index + 1) % 4
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    if index == 0:
                        lives = 6 if cheat.extra_live else 3
                        speed = 6.0 if cheat.increased_speed else 4.0
                        player, ghosts = initialize_entities(maze, player_start, lives, speed)
                        states.current_state = states.game
                    else:
                        states.current_state = main_screens[index]
            elif states.current_state == states.cheat:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
                    cheat_index = (cheat_index - 1) % 5
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
                    cheat_index = (cheat_index + 1) % 5
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    attr = cheat_attrs[cheat_index]
                    current_val = getattr(cheat, attr)
                    setattr(cheat, attr, not current_val)
            elif states.current_state == states.game:
                player.handle_input(event)
                if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                    states.current_state = states.pause
            elif states.current_state == states.pause:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                    states.current_state = states.game
                if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
                    pause_index = (pause_index - 1) % 2
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
                    pause_index = (pause_index + 1) % 2
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    if pause_index == 0:
                        states.current_state = states.game
                    elif pause_index == 1:
                        states.current_state = states.lose

        delta_time = clock.tick(60) / 1000

        bg_image = pygame.transform.scale(
            design.bg_image, (layout.screen_width, layout.screen_height)
        )
        if states.current_state != states.pause:
            screen.blit(bg_image, (0, 0))

        if states.current_state == states.menu:
            draw_menu(screen, layout, design, index)
        elif states.current_state == states.score:
            draw_scores(screen, layout, design, scores)
        elif states.current_state == states.cheat:
            draw_cheat(screen, layout, design, cheat_index, cheat)
        elif states.current_state == states.instruction:
            draw_instruction(screen, layout, design)
        elif states.current_state == states.pause:
            draw_pause(screen, layout, design, pause_index)
        elif states.current_state == states.game:
            player.update(maze, delta_time)

            # Check pacgum collection
            current_position = player.get_current_cell()

            collected = pacgums.collect(current_position)

            if collected is not None:
                score_manager.collect_pacgum(collected)

            if collected == "super":
                frightened = True
                frightened_start = pygame.time.get_ticks()

            if frightened and pygame.time.get_ticks() - frightened_start >= 7000:
                frightened = False

            # Check collision with ghosts/restart game
            for ghost in ghosts:
                distance_to_ghost = (
                    (ghost.x - player.x) ** 2 + (ghost.y - player.y) ** 2
                ) ** 0.5

                if distance_to_ghost < 0.5:
                    if not frightened and not cheat.invincibility:
                        player.lives -= 1
                        player, ghosts = initialize_entities(
                            maze, player_start, player.lives, speed
                        )
                        break
                    elif frightened:
                        if not ghost.eaten:
                            score_manager.collect_ghost()
                        ghost.eaten = True

            draw_maze(screen, layout, maze)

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
                design.font_24,
                score_manager.score,
            )

            draw_ghosts(screen, ghosts, layout, player, delta_time, frightened, cheat.ghost_freeze)

            draw_lives(screen, layout, player.lives)

            if player.lives <= 0:
                states.current_state = states.lose

        elif states.current_state == states.lose:
            draw_lose(screen, layout, design)
        pygame.display.flip()
    pygame.quit()
