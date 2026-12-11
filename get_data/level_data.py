from pydantic import BaseModel, model_validator
from typing import Self


class LevelSettings(BaseModel):
    number: int
    size: tuple[int, int]
    maze_color: tuple[int, int, int] = (0, 128, 0)
    time_limit: int | None = None
    pacgum_ratio: float = 0.7
    player_speed: float | None = None
    ghost_speed: float | None = None
    ghost_speed_increase_ratio: float | None = None
    level_time_ratio: float | None = None
    cherries_enabled: bool = False
    cherry_ratio: float = 0.1
    points_per_cherry: int = 100
    apples_enabled: bool = False
    apple_ratio: float = 0.1
    seconds_per_apple: int = 15
    watermelons_enabled: bool = False
    watermelon_ratio: float = 0.1
    speed_increase_per_watermelon: float = 0.03
    blueberries_enabled: bool = False
    blueberry_ratio: float = 0.1
    grapes_enabled: bool = False
    grape_ratio: float = 0.1
    bananas_enabled: bool = False
    banana_ratio: float = 0.1
    bat_enabled: bool = False

    @model_validator(mode="after")
    def validate_settings(self) -> Self:
        if self.number <= 0:
            raise ValueError("Level number must be positive")

        if any(dimension <= 0 for dimension in self.size):
            raise ValueError("Level dimensions must be positive")

        if any(not 0 <= channel <= 255 for channel in self.maze_color):
            raise ValueError("Maze color values must be between 0 and 255")

        if self.time_limit is not None and self.time_limit <= 0:
            raise ValueError("Time limit must be positive")

        if not 0 <= self.pacgum_ratio <= 1:
            raise ValueError("Pacgum ratio must be between 0 and 1")

        if self.player_speed is not None and self.player_speed <= 0:
            raise ValueError("Player speed must be more than 0")

        if self.ghost_speed is not None and self.ghost_speed <= 0:
            raise ValueError("Ghost speed must be more than 0")

        if (
            self.ghost_speed_increase_ratio is not None
            and self.ghost_speed_increase_ratio < 0
        ):
            raise ValueError("Ghost speed increase ratio cannot be negative")

        if (
            self.level_time_ratio is not None
            and self.level_time_ratio <= 0
        ):
            raise ValueError("Level time ratio must be positive")

        if not isinstance(self.cherries_enabled, bool):
            raise ValueError("Cherries enabled must be a boolean")

        if not 0 <= self.cherry_ratio <= 1:
            raise ValueError("Cherry ratio must be between 0 and 1")

        if self.points_per_cherry <= 0:
            raise ValueError("Points per cherry must be positive")

        if not isinstance(self.apples_enabled, bool):
            raise ValueError("Apples enabled must be a boolean")

        if not 0 <= self.apple_ratio <= 1:
            raise ValueError("Apple ratio must be between 0 and 1")

        if self.seconds_per_apple <= 0:
            raise ValueError("Seconds per apple must be positive")

        if not isinstance(self.watermelons_enabled, bool):
            raise ValueError("Watermelons enabled must be a boolean")

        if not 0 <= self.watermelon_ratio <= 1:
            raise ValueError("Watermelon ratio must be between 0 and 1")

        if self.speed_increase_per_watermelon <= 0:
            raise ValueError("Speed increase per watermelon must be positive")

        if not isinstance(self.blueberries_enabled, bool):
            raise ValueError("blueberries_enabled must be a boolean")

        if not 0 <= self.blueberry_ratio <= 1:
            raise ValueError("blueberry_ratio must be between 0 and 1")

        if not isinstance(self.grapes_enabled, bool):
            raise ValueError("grapes_enabled must be a boolean")

        if not 0 <= self.grape_ratio <= 1:
            raise ValueError("grape_ratio must be between 0 and 1")

        return self


class LevelsData(BaseModel):
    levels: list[LevelSettings]

    @model_validator(mode="after")
    def validate_levels(self) -> Self:
        if not self.levels:
            raise ValueError("At least one level must be configured")

        numbers = [level.number for level in self.levels]

        if len(numbers) != len(set(numbers)):
            raise ValueError("Level numbers must be unique")

        return self
