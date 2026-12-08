from dataclasses import dataclass

from pathlib import Path
import pygame

from game.player import Player
from game.ghosts import Ghost, RedGhost, BlueGhost, PinkGhost, OrangeGhost
from game.pacgums import PacgumManager
from game.objects import CherryManager, AppleManager, WatermelonManager, BlueberryManager, GrapeManager, ObjectsManager

from get_data.get_maze import init_maze
from utils.get_player_start import get_player_start

from visualization.visual_data import ScreenLayout
from visualization.draw import draw_maze
from visualization.assets import GameAssets


@dataclass
class LevelText:
    """Define a text element displayed during a level."""

    text: str
    position: tuple[float, float]
    color: tuple[int, int, int] = (255, 255, 255)
    scale: int = 2


class Level:
    """Represent a complete playable level."""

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
        background_path: str | Path = "assets/background.jpg",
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
        speed_increase_per_watermelon: float = 0.05,
        blueberries_enabled: bool = False,
        blueberry_ratio: float = 0.1,
        grapes_enabled: bool = False,
        grape_ratio: float = 0.1
    ) -> None:

        # Level information
        self.level_number = level_number
        self.width, self.height = size
        self.seed = seed
        self.time_limit = time_limit
        self.remaining_time = float(time_limit)
        self.elapsed_time = 0.0
        self.initial_ghost_speed = ghost_speed
        self.ghost_speed = ghost_speed
        self.ghost_speed_increase_ratio = ghost_speed_increase_ratio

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
    

        self.cherries = self.make_object_manager(
            CherryManager,
            game_assets.cherry_sprites,
            cherry_ratio,
            cherries_enabled,
            []
        )
        self.apples = self.make_object_manager(
            AppleManager,
            game_assets.apple_sprites,
            apple_ratio,
            apples_enabled,
            [self.cherries.objects]
        )
        self.watermelons = self.make_object_manager(
            WatermelonManager,
            game_assets.watermelon_sprites,
            watermelon_ratio,
            watermelons_enabled,
            [
                self.cherries.objects,
                self.apples.objects
            ]
        )
        self.blueberries = self.make_object_manager(
            BlueberryManager,
            game_assets.blueberry_sprites,
            blueberry_ratio,
            blueberries_enabled,
            [
                self.cherries.objects,
                self.apples.objects,
                self.watermelons.objects
            ]
        )
        self.grapes = self.make_object_manager(
            GrapeManager,
            game_assets.grape_sprites,
            grape_ratio,
            grapes_enabled,
            [
                self.cherries.objects,
                self.apples.objects,
                self.watermelons.objects,
                self.blueberries.objects
            ],
        )


        # Maze rendering
        self.maze_surface = pygame.Surface(
            (self.layout.screen_width, self.layout.screen_height),
            pygame.SRCALPHA,
        )
        draw_maze(self.maze_surface, self.layout, self.maze)

        # Level presentation
        self.background = self.load_background(background_path)
        self.texts = texts if texts is not None else []

    def make_object_manager(
        self,
        manager_cls: ObjectsManager,
        assets: list[str],
        ratio: float,
        enabled: bool,
        other_collectibles: list[ObjectsManager]
    ):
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

    def load_background(
        self,
        path: str | Path,
    ) -> pygame.Surface:
        """Load and resize the level background."""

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

    def apply_ghost_speeds(self) -> None:
        """Apply the current speed multiplier to every ghost."""

        elapsed_minutes = self.elapsed_time / 60

        multiplier = (
            1 + self.ghost_speed_increase_ratio * elapsed_minutes
        )

        self.ghost_speed = self.initial_ghost_speed * multiplier

        for ghost in self.ghosts:
            ghost.set_speed_multiplier(multiplier)

    def update_ghost_speeds(self, delta_time: float) -> None:
        """Update elapsed time and apply the new ghost speeds."""

        self.elapsed_time += delta_time
        self.apply_ghost_speeds()
