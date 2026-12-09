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
    """Create and initialize the player and four ghosts for a level.

    The entities are instantiated using the provided maze, player
    starting position, configuration values, and graphical assets.

    Args:
        maze: Maze representation used by the entities.
        player_start: Starting row and column of the player.
        lives: Initial number of player lives.
        player_speed: Initial player movement speed.
        ghost_speed: Base movement speed of the ghosts.
        game_assets: Collection of sprites used by the entities.

    Returns:
        A tuple containing the initialized player and the list of ghosts.
    """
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
