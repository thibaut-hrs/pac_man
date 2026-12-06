import random

from game.level import Level, LevelText
from visualization.assets import GameAssets
from get_data.parsing_config import BasicData


class LevelManager:
    """Manage level creation and game progression."""

    def __init__(
        self,
        data: BasicData,
        game_assets: GameAssets,
        level_settings: dict[int, dict] | None = None,
    ) -> None:

        self.data = data
        self.game_assets = game_assets

        self.level_numbers = data.levels
        self.level_index = 0

        self.current_level: Level | None = None

        # Optional presentation settings for each level
        self.level_settings = level_settings or {}

    @property
    def has_next_level(self) -> bool:
        return self.level_index + 1 < len(self.level_numbers)

    def start(self) -> Level:
        """Create the first level."""

        if not self.level_numbers:
            raise ValueError("No levels configured")

        self.level_index = 0

        return self.create_level(
            self.level_numbers[self.level_index],
            self.data.seed,
            self.data.lives,
        )

    def next_level(self) -> Level | None:
        """Create the next level, preserving remaining lives."""

        if self.current_level is None:
            raise RuntimeError("No current level")

        if not self.has_next_level:
            return None

        remaining_lives = self.current_level.player.lives

        self.level_index += 1

        level_number = self.level_numbers[self.level_index]

        # Generate a new random seed for subsequent levels
        seed = random.randint(0, 2**31 - 1)

        return self.create_level(
            level_number,
            seed,
            remaining_lives,
        )

    def create_level(
        self,
        level_number: int,
        seed: int,
        lives: int,
    ) -> Level:
        """Create and store a new level."""

        settings = self.level_settings.get(level_number, {})

        self.current_level = Level(
            level_number=level_number,
            size=self.data.level_size,
            seed=seed,
            lives=lives,
            game_assets=self.game_assets,
            time_limit=self.data.level_max_time,
            **settings,
        )

        return self.current_level
