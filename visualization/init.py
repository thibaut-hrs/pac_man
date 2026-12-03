from game.ghosts import RedGhost, OrangeGhost, PinkGhost, BlueGhost, Ghost
from game.player import Player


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