import pygame
import time

from visualization.draw import (
    draw_score, draw_timer, draw_lives, draw_speeds, draw_ghosts, draw_pause,
    draw_level, draw_key_info, draw_start_message, draw_nextlevel_screen,
    draw_fruit_collection, draw_new_collectible_screen, draw_new_bat_screen
)
from visualization.start_screens import (
    menu_screen, cheat_screen,
    instruction_screen, scores_screen
)
from visualization.end_screens import end_screen
from visualization.visual_data import (
    Images, MenuLayout, CheatMode, States, Indexes
)
from get_data.parsing_config import BasicData
from get_data.parsing_scores import get_scores
from visualization.end_screens import EndAnimation
from game.score import ScoreManager
from visualization.primitives import scale_image
from visualization.init import initialize_entities
from visualization.handle_events import (
    handle_cheat_events, handle_game_events, handle_menu_events,
    handle_pause_events, handle_end_events, handle_nextlevel_events
)
from visualization.assets import GameAssets

from game.level_manager import LevelManager
from game.level import Level

SCREEN_WIDTH = 2100
SCREEN_HEIGHT = 1500
PADDING = 150

CHEAT_EXTRA_LIVES = 3
CHEAT_SPEED_BONUS = 3

BAT_POINTS = 5000
BAT_COLLISION_DISTANCE = 0.5


def main_visual(data: BasicData) -> None:
    """Initialize and run the graphical interface of the Pac-Man game.

    Initializes Pygame, loads graphical assets, creates the game managers
    and initializes the different interface states. Then runs the main
    game loop, handling user events, updating game entities, managing
    level progression and rendering the appropriate screen.

    The game loop also controls the frame rate to maintain a consistent
    refresh frequency. Pygame is properly closed when the application
    exits.

    Args:
        data (BasicData): Configuration data containing the game settings,
            including player lives, movement speed and scoring rules.

    Returns:
        None
    """

    pygame.init()
    menu_layout = MenuLayout(SCREEN_WIDTH, SCREEN_HEIGHT, PADDING)
    images = Images()
    states = States()
    scores = get_scores(data.highscore_filename)
    cheat = CheatMode()
    indexes = Indexes()
    score_manager = ScoreManager(
        data.points_per_pacgum,
        data.points_per_super_pacgum,
        data.points_per_ghost
    )

    FRIGHTEN_DURATION = 7.0
    frightened = False
    end_animation: None | EndAnimation = None
    level_end_timer: None | float = None
    level_end_destination: None | str = None
    grapes_time: float | None = None
    bananas_time: float | None = None
    target_fps = 60
    target_frame_time = 1 / target_fps

    previous_frame_time = time.perf_counter()

    screen = pygame.display.set_mode((
        menu_layout.screen_width,
        menu_layout.screen_height
    ))

    assets = GameAssets()

    level_manager = LevelManager(
        data=data,
        game_assets=assets,
    )
    current_level: Level | None = None
    new_introductions: list = []
    collectible_index = 0

    bg_image = scale_image(
        images.bg_image,
        menu_layout.screen_width,
        menu_layout.screen_height
    )

    pygame.display.set_caption("Pac-man")
    while states.running:
        frame_start = time.perf_counter()

        delta_time = frame_start - previous_frame_time
        previous_frame_time = frame_start

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                states.running = False
                break
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if states.current_state == states.menu:
                    states.running = False

                elif states.current_state == states.pause_cheat:
                    states.current_state = states.pause

                else:
                    indexes = Indexes()
                    states.current_state = states.menu
            elif states.current_state == states.menu:
                indexes.main_index = handle_menu_events(
                    event,
                    indexes.main_index,
                    states
                )

                if states.current_state == states.game:
                    cheat.extra_lives_applied = False

                    start_lives = data.lives

                    current_level = level_manager.start(
                        data.lives,
                        data.player_speed
                    )
                    level_end_timer = None
                    level_end_destination = None

                    if cheat.extra_live:
                        current_level.player.lives += CHEAT_EXTRA_LIVES
                        start_lives += CHEAT_EXTRA_LIVES
                        cheat.extra_lives_applied = True

                    if cheat.increased_speed:
                        current_level.player.speed += CHEAT_SPEED_BONUS
                        current_level.player_speed = current_level.player.speed

                    score_manager.score = 0
                    frightened = False

            elif states.current_state == states.cheat:
                indexes.cheat_index = handle_cheat_events(
                    event,
                    indexes.cheat_index,
                    cheat
                )

            elif (
                states.current_state == states.game
                and level_end_timer is None
            ):

                if current_level is None:
                    raise RuntimeError(
                        "Cannot handle game events without an active level"
                    )

                handle_game_events(
                    event, current_level.player, states, cheat.level_skip
                )

            elif states.current_state == states.pause:
                indexes.pause_index = handle_pause_events(
                    event, indexes.pause_index, states
                )

            elif states.current_state == states.pause_cheat:
                if current_level is None:
                    raise RuntimeError(
                        "Cannot handle game events without an active level"
                    )
                previous_extra_lives = cheat.extra_live
                previous_increased_speed = cheat.increased_speed

                indexes.cheat_index = handle_cheat_events(
                    event,
                    indexes.cheat_index,
                    cheat
                )

                player = current_level.player

                # Extra lives
                if (
                    cheat.extra_live
                    and not previous_extra_lives
                    and not cheat.extra_lives_applied
                ):
                    player.lives += CHEAT_EXTRA_LIVES
                    start_lives += CHEAT_EXTRA_LIVES
                    cheat.extra_lives_applied = True

                # Increased speed
                if cheat.increased_speed != previous_increased_speed:
                    speed_change = (
                        CHEAT_SPEED_BONUS
                        if cheat.increased_speed
                        else -CHEAT_SPEED_BONUS
                    )

                    player.speed += speed_change
                    current_level.player_speed += speed_change

            elif states.current_state == states.next_level:
                handle_nextlevel_events(event, states)

                if states.current_state == states.game:
                    # Keep track of already unlocked collectibles
                    previous_collectibles = set(
                        level_manager.fruit_collection.fruits
                    )

                    # Create the next level
                    current_level = level_manager.next_level()
                    frightened = False

                    # Detect newly unlocked collectibles
                    new_introductions = [
                        ("collectible", name)
                        for name in level_manager.fruit_collection.fruits
                        if name not in previous_collectibles
                    ]

                    # Detect the bat
                    if (
                        current_level is not None
                        and current_level.bat is not None
                    ):
                        new_introductions.append(("bat", str(BAT_POINTS)))

                    if new_introductions:
                        collectible_index = 0
                        states.current_state = states.new_collectible

            elif states.current_state == states.new_collectible:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        collectible_index += 1

                        if collectible_index >= len(new_introductions):
                            states.current_state = states.game

            elif (
                states.current_state == states.lose
                or states.current_state == states.win
            ):
                handle_end_events(
                    event, states,
                    score_manager.score,
                    level_manager.level_index,
                    scores,
                    data.highscore_filename
                )

        if states.current_state not in (
            states.pause,
            states.pause_cheat,
            states.next_level,
        ):
            screen.blit(bg_image, (0, 0))

        if states.current_state == states.menu:
            menu_screen(screen, menu_layout, images, indexes.main_index)
        elif states.current_state == states.score:
            scores_screen(screen, menu_layout, images, scores)
        elif states.current_state == states.cheat:
            cheat_screen(
                screen, menu_layout, images, indexes.cheat_index, cheat
            )
        elif states.current_state == states.instruction:
            instruction_screen(screen, menu_layout, images)
        elif states.current_state == states.pause:
            draw_pause(screen, menu_layout, images, indexes.pause_index)
        elif states.current_state == states.pause_cheat:
            cheat_screen(
                screen,
                menu_layout,
                images,
                indexes.cheat_index,
                cheat,
                pause_style=True,
            )
        elif states.current_state == states.next_level:
            draw_nextlevel_screen(screen, menu_layout, images)

        elif states.current_state == states.new_collectible:
            if current_level is None:
                raise RuntimeError(
                    "Cannot handle game events without an active level"
                )

            # Draw the new level in the background
            screen.blit(current_level.background, (0, 0))
            screen.blit(current_level.maze_surface, (0, 0))

            # Get the current introduction
            introduction_type, introduction_name = (
                new_introductions[collectible_index]
            )

            # Draw the appropriate introduction screen
            if introduction_type == "collectible":
                draw_new_collectible_screen(
                    screen,
                    menu_layout,
                    images,
                    assets,
                    introduction_name,
                    collectible_index,
                    len(new_introductions),
                )

            elif introduction_type == "bat":
                draw_new_bat_screen(
                    screen,
                    menu_layout,
                    images,
                    assets,
                    BAT_POINTS
                )

        elif states.current_state == states.game:
            level = current_level
            if level is None:
                raise RuntimeError(
                    "Cannot handle game events without an active level"
                )

            # Start the transition when level is cleared
            transition_active = level_end_timer is not None
            if transition_active and level_end_timer is not None:
                level_end_timer += delta_time
                if (
                    level_end_timer >= 2.0
                    and level_end_destination is not None
                ):
                    states.current_state = level_end_destination
                    level_end_timer = None
                    level_end_destination = None

            maze = level.maze
            layout = level.layout
            player = level.player
            ghosts = level.ghosts
            pacgums = level.pacgums

            # Drawing Maze and Background
            screen.blit(level.background, (0, 0))

            if transition_active and level_end_timer is not None:
                flash = int(level_end_timer / 0.2) % 2 == 0
                maze_surface = (
                    level.maze_flash_surface if flash
                    else level.maze_surface
                )
            else:
                maze_surface = level.maze_surface

            screen.blit(maze_surface, (0, 0))

            # State set to lose if the timer is at 0
            if level.remaining_time <= 0:
                states.current_state = states.lose

            # Updating player position
            previous_position = (player.x, player.y)
            player.update(maze, delta_time)

            if not level.level_started:
                current_position = (player.x, player.y)
                if current_position != previous_position:
                    level.level_started = True

            # Start the level timer
            if level.level_started and not transition_active:
                level.remaining_time -= delta_time
                level.update_ghost_speeds(delta_time)

                # Update bat
                if level.bat is not None:
                    level.bat.update(
                        player.get_current_cell(),
                        delta_time,
                    )

                # Check pacgum collection
                current_position = player.get_current_cell()

                # Update bonus fruits spawning
                level.cherries.update(delta_time, current_position)
                level.apples.update(delta_time, current_position)
                level.watermelons.update(delta_time, current_position)
                level.blueberries.update(delta_time, current_position)
                level.grapes.update(delta_time, current_position)
                level.bananas.update(delta_time, current_position)

                collected = pacgums.collect(current_position)

                if collected is not None:
                    score_manager.collect_pacgum(collected)

                if collected == "super":
                    frightened = True
                    for ghost in ghosts:
                        ghost.set_frightened(FRIGHTEN_DURATION)
                        ghost.frightened = True
                    frightened_start = time.perf_counter()

                if (
                    (not pacgums.pacgums and not pacgums.super_pacgums)
                    or states.level_skip
                ):
                    level_end_timer = 0.0

                    if states.level_skip:
                        if (
                            current_level is not None
                            and current_level.watermelons.enabled
                        ):
                            level_manager.player_speed = (
                                level_manager.player_speed * 1.05
                            )
                        level_manager.ghost_speed = (
                            level_manager.ghost_speed * 1.20
                        )

                    if level_manager.has_next_level:
                        level_end_destination = states.next_level
                    else:
                        level_end_destination = states.win

                    frightened = False
                    states.level_skip = False

                # Cherry collection
                if level.cherries.collect(current_position):
                    level_manager.fruit_collection.collect("cherry")
                    score_manager.collect_cherry(level.points_per_cherry)

                # Apple collection
                if level.apples.collect(current_position):
                    level_manager.fruit_collection.collect("apple")
                    level.remaining_time += level.seconds_per_apple

                # Watermelon collection
                if level.watermelons.collect(current_position):
                    level_manager.fruit_collection.collect("watermelon")
                    player.speed *= (
                        1 + level.speed_increase_per_watermelon
                    )
                    # Keep the new speed for the next level
                    # and after losing a life
                    level.player_speed = player.speed

                # Blueberry collection
                if level.blueberries.collect(current_position):
                    level_manager.fruit_collection.collect("blueberry")
                    player.lives += 0.5

                # Grape collection
                if level.grapes.collect(current_position):
                    level_manager.fruit_collection.collect("grape")
                    if not cheat.ghost_freeze:
                        cheat.ghost_freeze = True
                        grapes_time = time.perf_counter()
                if (
                    grapes_time is not None
                    and time.perf_counter() - grapes_time >= 3.0
                ):
                    cheat.ghost_freeze = False
                    grapes_time = None

                # Banana collection
                if level.bananas.collect(current_position):
                    level_manager.fruit_collection.collect("banana")
                    if bananas_time is None and current_level is not None:
                        player.speed += CHEAT_SPEED_BONUS
                        current_level.player_speed += CHEAT_SPEED_BONUS
                    bananas_time = time.perf_counter()
                if (
                    current_level is not None
                    and bananas_time is not None
                    and time.perf_counter() - bananas_time >= 4.0
                ):
                    player.speed -= CHEAT_SPEED_BONUS
                    current_level.player_speed -= CHEAT_SPEED_BONUS
                    bananas_time = None

                # Check end of frightened timer
                if frightened:
                    frightened_timer = time.perf_counter() - frightened_start
                if (
                    frightened
                    and frightened_timer >= FRIGHTEN_DURATION
                ):
                    frightened = False

                    for ghost in ghosts:
                        if not ghost.eaten:
                            ghost.frightened = False
                            ghost.is_chasing = True
                            ghost.frightened_timer = 0.0
                            ghost.blink_timer = 0.0
                            ghost.blink_white = False

                # Check collision with bat
                if level.bat is not None:
                    distance_to_bat = (
                        (level.bat.x - player.x) ** 2
                        + (level.bat.y - player.y) ** 2
                    ) ** 0.5

                    if distance_to_bat < BAT_COLLISION_DISTANCE:
                        score_manager.add_points(BAT_POINTS)

                        level_end_timer = 0.0

                        if level_manager.has_next_level:
                            level_end_destination = states.next_level
                        else:
                            level_end_destination = states.win

                        frightened = False

                # Check collision with ghosts/restart game
                if level_end_timer is None:
                    for ghost in ghosts:
                        distance_to_ghost = (
                            (ghost.x - player.x) ** 2
                            + (ghost.y - player.y) ** 2
                            ) ** 0.5

                        if cheat.invincibility:
                            break

                        if distance_to_ghost < 0.5:

                            # Ignore ghosts returning to their corner
                            if ghost.eaten or ghost.collision_grace_timer > 0:
                                continue

                            # Eat frightened ghosts
                            if ghost.frightened:
                                score_manager.collect_ghost()
                                ghost.set_eaten()

                            # Normal ghosts hurt the player
                            elif ghost.is_chasing:
                                player.lives -= 1
                                frightened = False

                                if player.lives <= 0:
                                    states.current_state = states.lose
                                else:
                                    (
                                        level.player,
                                        level.ghosts
                                    ) = initialize_entities(
                                        level.maze,
                                        level.player_start,
                                        player.lives,
                                        level.player_speed,
                                        level.initial_ghost_speed,
                                        assets,
                                    )
                                    level.apply_ghost_speeds()

                                break

            pacgums.draw(
                screen,
                layout.cell_size,
                layout.offset_x,
                layout.offset_y,
            )

            level.cherries.draw(
                screen,
                layout.cell_size,
                layout.offset_x,
                layout.offset_y,
            )

            level.apples.draw(
                screen,
                layout.cell_size,
                layout.offset_x,
                layout.offset_y,
            )

            level.watermelons.draw(
                screen,
                layout.cell_size,
                layout.offset_x,
                layout.offset_y,
            )

            level.blueberries.draw(
                screen,
                layout.cell_size,
                layout.offset_x,
                layout.offset_y,
            )

            level.grapes.draw(
                screen,
                layout.cell_size,
                layout.offset_x,
                layout.offset_y,
            )

            level.bananas.draw(
                screen,
                layout.cell_size,
                layout.offset_x,
                layout.offset_y,
            )

            if level.bat is not None:
                level.bat.draw(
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

            draw_fruit_collection(
                screen,
                layout,
                level_manager.fruit_collection.fruits,
                assets,
            )

            draw_score(
                screen,
                score_manager.score,
            )

            draw_timer(
                screen,
                int(level.remaining_time)
            )

            draw_level(
                screen,
                level_manager.level_index + 1,
                layout,
            )

            draw_key_info(
                screen,
                layout,
                skip_cheat=cheat.level_skip
            )

            draw_ghosts(
                screen,
                ghosts,
                layout,
                player,
                delta_time,
                (
                    cheat.ghost_freeze
                    or not level.level_started
                    or transition_active
                )
            )

            if not level.level_started:
                draw_start_message(screen, layout)

            draw_lives(
                screen,
                layout,
                images,
                player.lives,
                start_lives
            )

            draw_speeds(
                screen,
                layout,
                player.speed,
                level_manager.base_player_speed,
                level.ghost_speed,
                level_manager.base_ghost_speed,
            )

            if player.lives <= 0:
                states.current_state = states.lose
                end_animation = None

        elif (
            states.current_state == states.lose
            or states.current_state == states.win
        ):
            if end_animation is None:
                end_animation = EndAnimation(layout, assets)
            end_animation.update(delta_time)

            end_animation.draw(screen)
            end_screen(
                screen, menu_layout, images, states.player_name,
                score_manager.score, states.current_state == states.win
            )

        pygame.display.flip()

    elapsed_time = time.perf_counter() - frame_start
    remaining_time = target_frame_time - elapsed_time

    if remaining_time > 0:
        time.sleep(remaining_time)

    pygame.quit()
