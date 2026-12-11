import random
import math

from game.level import Level
from visualization.assets import GameAssets
from get_data.parsing_config import BasicData
from get_data.level_data import LevelSettings
from game.fruit_collection import FruitCollection


class LevelManager:
    """Manage level creation and game progression."""

    def __init__(
        self,
        data: BasicData,
        game_assets: GameAssets
    ) -> None:

        self.data = data
        self.game_assets = game_assets

        if data.levels is None:
            raise ValueError("No level configuration loaded")

        self.levels = data.levels.levels
        self.level_index = 0
        self.current_level: Level | None = None

        self.base_player_speed: float = data.player_speed
        self.base_ghost_speed: float = data.ghost_speed
        self.player_speed: float = data.player_speed
        self.ghost_speed: float = data.ghost_speed

        self.fruit_collection = FruitCollection()

    @property
    def has_next_level(self) -> bool:
        return self.level_index + 1 < len(self.levels)

    def start(self, lives: float, player_speed: float) -> Level:
        """Create the first level."""

        if not self.levels:
            raise ValueError("No levels configured")

        self.level_index = 0
        self.base_player_speed = player_speed
        self.base_ghost_speed = self.data.ghost_speed
        self.fruit_collection = FruitCollection()

        return self.create_level(
            self.levels[self.level_index],
            self.data.seed,
            lives,
            player_speed,
            self.data.ghost_speed,
            self.data.ghost_speed_increase_ratio,
        )

    def create_level(
        self,
        settings: LevelSettings,
        seed: int,
        lives: float,
        player_speed: float,
        ghost_speed: float,
        ghost_speed_increase_ratio: float
    ) -> Level:
        """Create the next level, preserving remaining lives."""
        effective_player_speed = (
            settings.player_speed
            if settings.player_speed is not None
            else player_speed
        )

        effective_ghost_speed = (
            settings.ghost_speed
            if settings.ghost_speed is not None
            else ghost_speed
        )

        effective_ghost_speed_increase_ratio = (
            settings.ghost_speed_increase_ratio
            if settings.ghost_speed_increase_ratio is not None
            else ghost_speed_increase_ratio
        )

        effective_level_time_ratio = (
            settings.level_time_ratio
            if settings.level_time_ratio is not None
            else self.data.level_time_ratio
        )

        calculated_time_limit = math.ceil(
            (settings.size[0] * settings.size[1])
            / (effective_level_time_ratio * math.sqrt(effective_player_speed))
        )

        self.current_level = Level(
            level_number=settings.number,
            size=settings.size,
            maze_color=settings.maze_color,
            seed=seed,
            lives=lives,
            player_speed=effective_player_speed,
            ghost_speed=effective_ghost_speed,
            ghost_speed_increase_ratio=effective_ghost_speed_increase_ratio,
            game_assets=self.game_assets,
            time_limit=(
                settings.time_limit
                if settings.time_limit is not None
                else calculated_time_limit
            ),
            pacgum_ratio=settings.pacgum_ratio,
            cherries_enabled=settings.cherries_enabled,
            cherry_ratio=settings.cherry_ratio,
            points_per_cherry=settings.points_per_cherry,
            apples_enabled=settings.apples_enabled,
            apple_ratio=settings.apple_ratio,
            seconds_per_apple=settings.seconds_per_apple,
            watermelons_enabled=settings.watermelons_enabled,
            watermelon_ratio=settings.watermelon_ratio,
            speed_increase_per_watermelon=(
                settings.speed_increase_per_watermelon
            ),
            blueberries_enabled=settings.blueberries_enabled,
            blueberry_ratio=settings.blueberry_ratio,
            grapes_enabled=settings.grapes_enabled,
            grape_ratio=settings.grape_ratio,
            bananas_enabled=settings.bananas_enabled,
            banana_ratio=settings.banana_ratio,
            bat_enabled=settings.bat_enabled,
        )

        # Unlock fruits available in this level
        if settings.cherries_enabled:
            self.fruit_collection.unlock("cherry")

        if settings.apples_enabled:
            self.fruit_collection.unlock("apple")

        if settings.watermelons_enabled:
            self.fruit_collection.unlock("watermelon")

        if settings.blueberries_enabled:
            self.fruit_collection.unlock("blueberry")

        if settings.grapes_enabled:
            self.fruit_collection.unlock("grape")

        if settings.bananas_enabled:
            self.fruit_collection.unlock("banana")

        return self.current_level

    def next_level(self) -> Level | None:
        if self.current_level is None:
            raise RuntimeError("No current level")

        if not self.has_next_level:
            return None

        # Keep the resources from the previous level
        remaining_lives = self.current_level.player.lives
        remaining_time = self.current_level.remaining_time
        current_player_speed = self.current_level.player_speed
        current_ghost_speed = self.current_level.ghost_speed

        self.level_index += 1

        level_settings = self.levels[self.level_index]
        seed = random.randint(0, 2**31 - 1)

        next_level = self.create_level(
            level_settings,
            seed,
            remaining_lives,
            player_speed=current_player_speed,
            ghost_speed=current_ghost_speed,
            ghost_speed_increase_ratio=self.data.ghost_speed_increase_ratio
        )

        # Add the remaining time from the previous level
        next_level.remaining_time += remaining_time

        return next_level
