import random

from game.level import Level, LevelText
from visualization.assets import GameAssets
from get_data.parsing_config import BasicData
from get_data.level_data import LevelSettings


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

    @property
    def has_next_level(self) -> bool:
        return self.level_index + 1 < len(self.levels)

    def start(self) -> Level:
        """Create the first level."""

        if not self.levels:
            raise ValueError("No levels configured")

        self.level_index = 0

        return self.create_level(
            self.levels[self.level_index],
            self.data.seed,
            self.data.lives,
        )

    def create_level(
        self,
        settings: LevelSettings,
        seed: int,
        lives: int,
    ) -> Level:
        """Create the next level, preserving remaining lives."""
        self.current_level = Level(
            level_number=settings.number,
            size=settings.size,
            seed=seed,
            lives=lives,
            game_assets=self.game_assets,
            time_limit=settings.time_limit or self.data.level_max_time,
            pacgum_ratio=settings.pacgum_ratio,
        )

        return self.current_level

    def next_level(self) -> Level | None:
        if self.current_level is None:
            raise RuntimeError("No current level")

        if not self.has_next_level:
            return None

        remaining_lives = self.current_level.player.lives
        self.level_index += 1

        level_settings = self.levels[self.level_index]
        seed = random.randint(0, 2**31 - 1)

        return self.create_level(
            level_settings,
            seed,
            remaining_lives,
        )
