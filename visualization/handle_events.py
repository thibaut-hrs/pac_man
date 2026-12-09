import pygame

from game.player import Player
from visualization.visual_data import CheatMode, States
from get_data.parsing_scores import push_scores


def handle_menu_events(
    event: pygame.event.Event,
    index: int, states: States,
) -> int:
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
    level_index: int
) -> None:
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RETURN:
            if states.player_name.strip() != "":
                states.scores.append(
                    (states.player_name, score, level_index + 1)
                )
                states.scores.sort(key=lambda x: x[1], reverse=True)

                push_scores(states.scores)

                states.current_state = states.score
                states.player_name = ""
        elif event.key == pygame.K_BACKSPACE:
            states.player_name = states.player_name[:-1]
        else:
            if event.unicode.isprintable() and len(states.player_name) < 15:
                states.player_name += event.unicode


def handle_nextlevel_events(event: pygame.event.Event, states: States) -> None:
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RETURN:
            states.current_state = states.game
