from game.ghosts import RedGhost, OrangeGhost, PinkGhost, BlueGhost, Ghost
from game.player import Player
from visualization.assets import GameAssets


def initialize_entities(
    maze: list[list[int]],
    player_start: tuple[int, int],
    lives: int,
    game_assets: GameAssets
) -> tuple[Player, list[Ghost]]:
    player = Player(player_start, lives, game_assets.player_sprites)
    ghosts = [
        RedGhost(maze),
        BlueGhost(maze),
        PinkGhost(maze),
        OrangeGhost(maze)
    ]
    return player, ghosts