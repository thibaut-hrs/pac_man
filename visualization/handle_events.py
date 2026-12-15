import pygame

from game.player import Player
from visualization.visual_data import CheatMode, States
from get_data.parsing_scores import push_scores
from pathlib import Path


def handle_menu_events(
    event: pygame.event.Event,
    index: int, states: States,
) -> int:
    """Handle keyboard input in the main menu.

    Updates the selected menu option or changes the current game state
    when the player confirms a selection.

    Args:
        event: Pygame event to process.
        index: Index of the currently selected menu option.
        states: Object containing the current game state.

    Returns:
        Updated index of the selected menu option.
    """
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_UP:
            index = (index - 1) % 4
        elif event.key == pygame.K_DOWN:
            index = (index + 1) % 4
        elif event.key == pygame.K_RETURN:
            if index == 0:
                states.current_state = states.game
            else:
                main_screens = [
                    "start",
                    states.score,
                    states.cheat,
                    states.instruction
                ]
                states.current_state = main_screens[index]
    return index


def handle_cheat_events(
    event: pygame.event.Event,
    cheat_index: int,
    cheat: CheatMode
) -> int:
    """Handle keyboard input in the cheat menu.

    Allows the player to navigate between cheat options and toggle
    their activation states. Enabling ghost freeze also enables
    invincibility.

    Args:
        event: Pygame event to process.
        cheat_index: Index of the currently selected cheat option.
        cheat: Object containing the cheat mode settings.

    Returns:
        Updated index of the selected cheat option.
    """
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_UP:
            cheat_index = (cheat_index - 1) % 5
        elif event.key == pygame.K_DOWN:
            cheat_index = (cheat_index + 1) % 5
        elif event.key == pygame.K_RETURN:
            attr = cheat.cheat_attrs[cheat_index]
            setattr(cheat, attr, not getattr(cheat, attr))
        if cheat.ghost_freeze:
            cheat.invincibility = True
    return cheat_index


def handle_game_events(
    event: pygame.event.Event,
    player: Player,
    states: States,
    cheat_skip: bool
) -> None:
    """Handle keyboard input during gameplay.

    Forwards movement events to the player and handles pause and
    level-skip commands.

    Args:
        event: Pygame event to process.
        player: Player receiving the movement input.
        states: Object containing the current game state.
        cheat_skip: Whether the level-skip cheat is enabled.
    """
    player.handle_input(event)
    if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
        states.current_state = states.pause
    if event.type == pygame.KEYDOWN and event.key == pygame.K_n and cheat_skip:
        states.level_skip = True


def handle_pause_events(
    event: pygame.event.Event,
    pause_index: int,
    states: States
) -> int:
    """Handle keyboard input in the pause menu.

    Allows the player to resume the game, open the cheat menu,
    or return to the main menu.

    Args:
        event: Pygame event to process.
        pause_index: Index of the currently selected pause menu option.
        states: Object containing the current game state.

    Returns:
        Updated index of the selected pause menu option.
    """
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_p:
            states.current_state = states.game
        elif event.key == pygame.K_UP:
            pause_index = (pause_index - 1) % 3
        elif event.key == pygame.K_DOWN:
            pause_index = (pause_index + 1) % 3
        elif event.key == pygame.K_RETURN:
            if pause_index == 0:
                states.current_state = states.game
            elif pause_index == 1:
                states.current_state = states.pause_cheat
            elif pause_index == 2:
                states.current_state = states.menu

    return pause_index


def handle_end_events(
    event: pygame.event.Event,
    states: States,
    score: int,
    level_index: int,
    scores: list[tuple[str, int, int]],
    score_file: Path
) -> None:
    """Handle keyboard input on the game-over and victory screens.

    Allows the player to enter their name, remove characters,
    and submit their score to the persistent highscore system.

    The score is submitted only when the entered name is not empty.

    Args:
        event: Pygame event to process.
        states: Object containing the player name and game state.
        score: Final score achieved by the player.
        level_index: Zero-based index of the last completed level.
        scores: All list of saved scores of previuos player.
        score_file: Path of the score file where scores are stocked.
    """

    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RETURN:
            if states.player_name.strip() != "":
                scores.append(
                    (states.player_name, score, level_index + 1)
                )
                scores.sort(key=lambda x: x[1], reverse=True)

                push_scores(scores, score_file)

                states.current_state = states.score
                states.player_name = ""
        elif event.key == pygame.K_BACKSPACE:
            states.player_name = states.player_name[:-1]
        else:
            if (
                (event.unicode.isalnum() or event.unicode.isspace())
                and len(states.player_name) < 15
            ):
                if event.unicode.isspace():
                    states.player_name += " "
                else:
                    states.player_name += event.unicode


def handle_nextlevel_events(event: pygame.event.Event, states: States) -> None:
    """Handle keyboard input on the level transition screen.

    Starts the next level when the player presses Enter.

    Args:
        event: Pygame event to process.
        states: Object containing the current game state.
    """
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RETURN:
            states.current_state = states.game
