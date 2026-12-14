from pydantic import BaseModel, model_validator, ValidationError
from typing import Any
from pathlib import Path
import sys
import json
from utils.resource_path import get_base_path
from get_data.level_data import LevelsData
from get_data.parsing_levels import parsing_levels


class BasicData(BaseModel):
    """Store and validate the main game configuration.

    Attributes:
        highscore_filename: Path to the file storing high scores.
        levels_filename: Path to the file containing level configurations.
        levels: Optional validated collection of level configurations.
        lives: Number of lives initially given to the player.
        pacgum: Number of pacgums required to complete a level.
        player_speed: Initial player movement speed.
        ghost_speed: Initial ghost movement speed.
        ghost_speed_increase_ratio: Ghost speed increase ratio between levels.
        points_per_pacgum: Points awarded for collecting a normal pacgum.
        points_per_super_pacgum: Points awarded for collecting a super pacgum.
        points_per_ghost: Points awarded for eating a ghost.
        seed: Random seed used by the game.
        level_time_ratio: Ratio used to calculate the time limit of a level.
    """
    highscore_filename: Path = Path("high_score.json")
    levels_filename: Path = Path("levels.json")
    levels: LevelsData | None = None
    lives: int = 3
    pacgum: int = 42
    player_speed: float = 3.0
    ghost_speed: float = 1.0
    ghost_speed_increase_ratio: float = 0.05
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    seed: int = 42
    level_time_ratio: float = 1.67

    @model_validator(mode='before')
    @classmethod
    def handle_missing_or_invalid(cls, values: Any) -> Any:
        """Fill missing configuration values and replace invalid ones.

        Missing fields receive their default values. Invalid values for
        supported numeric fields are also replaced with their defaults.
        Warnings are printed when a replacement is necessary.

        Args:
            values: Raw configuration data provided before model validation.

        Returns:
            The configuration data with missing or invalid values replaced
            by their defaults, or the original input if it is not a dictionary.
        """
        if not isinstance(values, dict):
            return values

        defaults = {
            "highscore_filename": Path("high_score.json"),
            "levels_filename": Path("levels.json"),
            "lives": 3,
            "pacgum": 42,
            "player_speed": 4.0,
            "ghost_speed": 3.0,
            "ghost_speed_increase_ratio": 0.05,
            "points_per_pacgum": 10,
            "points_per_super_pacgum": 50,
            "points_per_ghost": 200,
            "seed": 42,
            "level_time_ratio": 1.67
        }

        positive_int_fields = {
            "lives", "pacgum", "points_per_pacgum",
            "points_per_super_pacgum", "points_per_ghost",
            "seed"
        }

        positive_float_fields = {
            "player_speed", "ghost_speed", "level_time_ratio"
        }

        non_negative_float_fields = {
            "ghost_speed_increase_ratio",
        }

        for field, default_val in defaults.items():
            if field not in values:
                print(
                    f"Warning: Missing field '{field}'. "
                    f"Using default: {default_val}"
                )
                values[field] = default_val
            else:
                val = values[field]
                if field in positive_int_fields:
                    if (
                        isinstance(val, bool)
                        or not isinstance(val, int) or val <= 0
                    ):
                        print(
                            f"Warning: Invalid value for '{field}' ({val}). "
                            f"Clamping to default: {default_val}"
                        )
                        values[field] = default_val

                if field in positive_float_fields:
                    if (
                        isinstance(val, bool)
                        or not isinstance(val, (int, float)) or val <= 0
                    ):
                        print(
                            f"Warning: Invalid value for '{field}' ({val}). "
                            f"Clamping to default: {default_val}"
                        )
                        values[field] = default_val

                if field in non_negative_float_fields:
                    if (
                        isinstance(val, bool)
                        or not isinstance(val, (int, float)) or val < 0
                    ):
                        print(
                            f"Warning: Invalid value for '{field}' ({val}). "
                            f"Clamping to default: {default_val}"
                        )
                        values[field] = default_val

        return values


def parsing_config() -> BasicData:
    """Load and validate the main game configuration.

    The configuration file path is determined from the command-line
    arguments. If no path is provided, the default config.json file
    is used.

    The function removes comment lines before parsing the JSON data,
    validates the configuration, resolves the levels file path and
    loads the level configurations.

    Returns:
        A validated BasicData instance.

    Raises:
        ValueError: If the command-line arguments are invalid or the
            configuration file does not have a JSON extension.

    SystemExit:
        If the configuration file cannot be found or contains invalid JSON.
    """
    if len(sys.argv) == 1:
        config_path = get_base_path() / "config.json"
    elif len(sys.argv) > 2:
        raise ValueError("There should be one argument")
    else:
        config_path = Path(sys.argv[1])
    if config_path.suffix != ".json":
        raise ValueError("The argument should be a json file!")

    try:
        with open(config_path, "r") as f:
            lines = f.readlines()
        clean_lines = [
            line for line in lines
            if not line.strip().startswith(("#", "//"))
        ]
        raw_data = json.loads("".join(clean_lines))

        data = BasicData(**raw_data)

        if not data.levels_filename.is_absolute():
            candidate = get_base_path() / data.levels_filename
            data = data.model_copy(update={"levels_filename": candidate})

        data = data.model_copy(
            update={"levels": parsing_levels(data.levels_filename)}
        )

        return data

    except ValidationError as e:
        print(f"Critical Validation Error: {config_path}. {e}",
              file=sys.stderr)
        return BasicData()

    except FileNotFoundError as error:
        raise ValueError(
            f"Config file not found: {config_path}"
        ) from error

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON in config file: {config_path} "
            f"(line {error.lineno}, column {error.colno})"
        ) from error

    except OSError as error:
        raise ValueError(
            f"Unable to read config file: {config_path}"
        ) from error
