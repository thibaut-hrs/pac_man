from game.ghosts import RedGhost, OrangeGhost, PinkGhost, BlueGhost, Ghost
from game.player import Player
from visualization.assets import GameAssets


def initialize_entities(
    maze: list[list[int]],
    player_start: tuple[int, int],
    lives: float,
    player_speed: float,
    ghost_speed: float,
    game_assets: GameAssets
) -> tuple[Player, list[Ghost]]:

    player = Player(
        player_start,
        lives,
        player_speed,
        game_assets.player_sprites
    )

    ghosts = [
        RedGhost(
            maze,
            game_assets.ghost_sprites["RedGhost"],
            ghost_speed
        ),
        BlueGhost(
            maze,
            game_assets.ghost_sprites["BlueGhost"],
            ghost_speed
        ),
        PinkGhost(
            maze,
            game_assets.ghost_sprites["PinkGhost"],
            ghost_speed
        ),
        OrangeGhost(
            maze,
            game_assets.ghost_sprites["OrangeGhost"],
            ghost_speed
        ),
    ]
    return player, ghosts
