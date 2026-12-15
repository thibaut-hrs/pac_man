from dataclasses import dataclass
from pathlib import Path
import pygame

from game.player import Player
from game.ghosts import Ghost, RedGhost, BlueGhost, PinkGhost, OrangeGhost
from game.bat import Bat
from game.pacgums import PacgumManager
from game.objects import (
    CherryManager,
    AppleManager,
    WatermelonManager,
    BlueberryManager,
    GrapeManager,
    BananaManager,
    ObjectsManager
)
from get_data.get_maze import init_maze
from utils.get_player_start import get_player_start

from visualization.visual_data import ScreenLayout
from visualization.draw import draw_maze
from visualization.assets import GameAssets


@dataclass
class LevelText:
    """Define a text element displayed during a level.

    Attributes:
        text: Text content to display.
        position: Text position as an (x, y) tuple in screen coordinates.
        color: RGB color used to render the text.
        scale: Rendering scale applied to the text.
    """
    text: str
    position: tuple[float, float]
    color: tuple[int, int, int] = (255, 255, 255)
    scale: int = 2


class Level:
    """Represent a complete playable level.

    Initializes and manages the maze, player, ghosts, collectibles,
    optional bat, graphical surfaces and level-specific gameplay settings.
    """

    def __init__(
        self,
        level_number: int,
        size: tuple[int, int],
        seed: int,
        lives: float,
        player_speed: float,
        ghost_speed: float,
        ghost_speed_increase_ratio: float,
        game_assets: GameAssets,
        background_path: str | Path | None = None,
        background_color: tuple[int, int, int] = (8, 8, 16),
        maze_color: tuple[int, int, int] = (0, 128, 0),
        texts: list[LevelText] | None = None,
        time_limit: int = 90,
        pacgum_ratio: float = 0.7,
        cherries_enabled: bool = False,
        cherry_ratio: float = 0.1,
        points_per_cherry: int = 100,
        apples_enabled: bool = False,
        apple_ratio: float = 0.1,
        seconds_per_apple: int = 15,
        watermelons_enabled: bool = False,
        watermelon_ratio: float = 0.1,
        speed_increase_per_watermelon: float = 0.03,
        blueberries_enabled: bool = False,
        blueberry_ratio: float = 0.1,
        grapes_enabled: bool = False,
        grape_ratio: float = 0.1,
        bananas_enabled: bool = False,
        banana_ratio: float = 0.1,
        bat_enabled: bool = False
    ) -> None:
        """Initialize a level and all its gameplay components.

        Generates the maze, initializes the player and ghosts, creates the
        collectible managers and prepares the graphical surfaces used to
        render the level.

        Args:
            level_number: Number identifying the level.
            size: Maze dimensions as a (width, height) tuple.
            seed: Random seed used for maze generation.
            lives: Initial number of player lives.
            player_speed: Initial player movement speed in maze
                cells per second.
            ghost_speed: Initial ghost movement speed in maze cells per second.
            ghost_speed_increase_ratio: Rate at which ghost speed increases
                over elapsed time.
            game_assets: Loaded sprites and graphical assets required by
                the level entities.
            background_path: Optional path to the background image.
                If None, a solid-color background is created.
            background_color: RGB color used when no background
                image is provided.
            maze_color: RGB color used to render the maze.
            texts: Optional list of text elements displayed during the level.
            time_limit: Initial time limit of the level in seconds.
            pacgum_ratio: Probability of placing a normal pacgum in an eligible
                maze cell.
            cherries_enabled: Whether cherries can spawn in the level.
            cherry_ratio: Spawn frequency factor for cherries.
            points_per_cherry: Number of points awarded for
                collecting a cherry.
            apples_enabled: Whether apples can spawn in the level.
            apple_ratio: Spawn frequency factor for apples.
            seconds_per_apple: Number of seconds added to the remaining time
                when an apple is collected.
            watermelons_enabled: Whether watermelons can spawn in the level.
            watermelon_ratio: Spawn frequency factor for watermelons.
            speed_increase_per_watermelon: Relative player speed increase
                granted by collecting a watermelon.
            blueberries_enabled: Whether blueberries can spawn in the level.
            blueberry_ratio: Spawn frequency factor for blueberries.
            grapes_enabled: Whether grapes can spawn in the level.
            grape_ratio: Spawn frequency factor for grapes.
            bananas_enabled: Whether bananas can spawn in the level.
            banana_ratio: Spawn frequency factor for bananas.
            bat_enabled: Whether the bat is enabled in the level.
        """

        # Level information
        self.level_number = level_number
        self.level_started = False
        self.width, self.height = size
        self.seed = seed
        self.time_limit = time_limit
        self.remaining_time = float(time_limit)
        self.elapsed_time = 0.0
        self.initial_ghost_speed = ghost_speed
        self.ghost_speed = ghost_speed
        self.ghost_speed_increase_ratio = ghost_speed_increase_ratio
        self.bat_enabled = bat_enabled

        # Maze initialization
        self.maze = init_maze(size, seed)
        self.layout = ScreenLayout(self.maze)

        # Player initialization
        self.player_start = get_player_start(self.maze)
        self.player = Player(
            self.player_start,
            lives,
            player_speed,
            game_assets.player_sprites,
        )

        # Ghost initialization
        self.ghosts: list[Ghost] = [
            RedGhost(
                self.maze,
                game_assets.ghost_sprites["RedGhost"],
                ghost_speed
            ),
            BlueGhost(
                self.maze,
                game_assets.ghost_sprites["BlueGhost"],
                ghost_speed
            ),
            PinkGhost(
                self.maze,
                game_assets.ghost_sprites["PinkGhost"],
                ghost_speed
            ),
            OrangeGhost(
                self.maze,
                game_assets.ghost_sprites["OrangeGhost"],
                ghost_speed
            ),
        ]

        # Bat initialization
        self.bat = None

        if self.bat_enabled:
            occupied_positions = {
                (self.player.row, self.player.col),
                *((ghost.row, ghost.col) for ghost in self.ghosts),
            }

            available_positions = [
                (row, col)
                for row in range(len(self.maze))
                for col in range(len(self.maze[0]))
                if (
                    self.maze[row][col] != 15
                    and (row, col) not in occupied_positions
                )
            ]

            if available_positions:
                bat_start = max(
                    available_positions,
                    key=lambda pos: (
                        abs(pos[0] - self.player.row)
                        + abs(pos[1] - self.player.col)
                    ),
                )

                self.bat = Bat(
                    maze=self.maze,
                    position=bat_start,
                    speed=player_speed * 1.25,
                    sprites=game_assets.bat_sprites,
                )

        self.player_speed = player_speed
        self.ghost_speed = ghost_speed

        # Pacgum initialization
        self.pacgums = PacgumManager(
            self.maze,
            self.player_start,
            ratio=pacgum_ratio,
        )

        self.player_speed = player_speed
        self.ghost_speed = ghost_speed

        self.points_per_cherry = points_per_cherry
        self.seconds_per_apple = seconds_per_apple
        self.speed_increase_per_watermelon = speed_increase_per_watermelon

        occupied: set[tuple[int, int]] = set()

        self.cherries = self.make_object_manager(
            CherryManager,
            game_assets.cherry_sprites,
            cherry_ratio,
            cherries_enabled,
            occupied.copy(),
        )
        occupied.update(self.cherries.objects)

        self.apples = self.make_object_manager(
            AppleManager,
            game_assets.apple_sprites,
            apple_ratio,
            apples_enabled,
            occupied.copy(),
        )
        occupied.update(self.apples.objects)

        self.watermelons = self.make_object_manager(
            WatermelonManager,
            game_assets.watermelon_sprites,
            watermelon_ratio,
            watermelons_enabled,
            occupied.copy(),
        )
        occupied.update(self.watermelons.objects)

        self.blueberries = self.make_object_manager(
            BlueberryManager,
            game_assets.blueberry_sprites,
            blueberry_ratio,
            blueberries_enabled,
            occupied.copy(),
        )
        occupied.update(self.blueberries.objects)

        self.grapes = self.make_object_manager(
            GrapeManager,
            game_assets.grape_sprites,
            grape_ratio,
            grapes_enabled,
            occupied.copy(),
        )

        occupied.update(self.grapes.objects)
        self.bananas = self.make_object_manager(
            BananaManager,
            game_assets.banana_sprites,
            banana_ratio,
            bananas_enabled,
            occupied.copy()
        )
        # Maze rendering
        self.maze_surface = pygame.Surface(
            (self.layout.screen_width, self.layout.screen_height),
            pygame.SRCALPHA,
        )
        draw_maze(
            self.maze_surface,
            self.layout,
            self.maze,
            maze_color,
        )

        # End of game white maze (for blinking)
        self.maze_flash_surface = pygame.Surface(
            (self.layout.screen_width, self.layout.screen_height),
            pygame.SRCALPHA,
        )
        draw_maze(
            self.maze_flash_surface,
            self.layout,
            self.maze,
            (255, 255, 255),
        )

        # Level presentation
        self.background = self.create_background(
            background_path,
            background_color,
        )
        self.texts = texts if texts is not None else []

    def make_object_manager(
        self,
        manager_cls: type[ObjectsManager],
        assets: list[pygame.Surface],
        ratio: float,
        enabled: bool,
        other_collectibles: set[tuple[int, int]]
    ) -> ObjectsManager:
        """Create and initialize a collectible object manager.

        Provides the manager with the maze, player starting position,
        pacgums and positions already occupied by other collectibles.

        Args:
            manager_cls: ObjectsManager subclass to instantiate.
            assets: Animation frames used by the collectible.
            ratio: Spawn frequency factor for the collectible.
            enabled: Whether the collectible is enabled in the level.
            other_collectibles: Positions occupied by other collectible types.

        Returns:
            Initialized collectible object manager.
        """
        manager = manager_cls(
            maze=self.maze,
            player_start=self.player_start,
            pacgums=self.pacgums.pacgums,
            super_pacgums=self.pacgums.super_pacgums,
            assets=assets,
            ratio=ratio,
            enabled=enabled,
            other_collectibles=other_collectibles,
        )
        return manager

    def create_background(
        self,
        path: str | Path | None,
        color: tuple[int, int, int],
    ) -> pygame.Surface:
        """Create the level background from an image or a solid color.

        If a path is provided, the corresponding image is loaded and scaled
        to the dimensions of the game screen. Otherwise, a surface filled
        with the specified color is created.

        Args:
            path: Optional path to the background image.
            color: RGB color used when no image path is provided.

        Returns:
            Pygame surface containing the level background.

        Raises:
            RuntimeError: If the specified background image cannot be loaded.
        """

        if path is not None:
            try:
                image = pygame.image.load(str(path))
                return pygame.transform.scale(
                    image,
                    (self.layout.screen_width, self.layout.screen_height),
                )
            except (pygame.error, FileNotFoundError) as error:
                raise RuntimeError(
                    f"Unable to load level background: {path}"
                ) from error

        background = pygame.Surface(
            (self.layout.screen_width, self.layout.screen_height)
        )
        background.fill(color)

        return background

    def apply_ghost_speeds(self) -> None:
        """Apply the current time-based speed multiplier to every ghost.

        The multiplier increases according to the elapsed level time and
        the configured ghost speed increase ratio.
        """

        elapsed_minutes = self.elapsed_time / 60

        multiplier = (
            1 + self.ghost_speed_increase_ratio * elapsed_minutes
        )

        new_speed = self.initial_ghost_speed * multiplier
        if new_speed > 15:
            return
        self.ghost_speed = new_speed

        for ghost in self.ghosts:
            ghost.set_speed_multiplier(multiplier)

    def update_ghost_speeds(self, delta_time: float) -> None:
        """Update elapsed level time and recalculate ghost speeds.

        Args:
            delta_time: Time elapsed since the previous update, in seconds.
        """

        self.elapsed_time += delta_time
        self.apply_ghost_speeds()
