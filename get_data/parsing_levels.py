import json

from pathlib import Path
from pydantic import ValidationError

from get_data.level_data import LevelsData


def parsing_levels(
    filepath: str | Path,
    config_directory: str | Path | None = None,
) -> LevelsData:
    path = Path(filepath)

    # Resolve relative paths from the config directory
    if not path.is_absolute() and config_directory is not None:
        path = Path(config_directory) / path

    try:
        with path.open("r", encoding="utf-8") as file:
            lines = file.readlines()

        clean_lines = [
            line for line in lines
            if not line.strip().startswith(("#", "//"))
        ]

        raw_data = json.loads("".join(clean_lines))

    except FileNotFoundError as error:
        raise ValueError(
            f"Levels file not found: {path}"
        ) from error

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON in levels file: {path} "
            f"(line {error.lineno}, column {error.colno})"
        ) from error

    except OSError as error:
        raise ValueError(
            f"Unable to read levels file: {path}"
        ) from error

    try:
        return LevelsData.model_validate(raw_data)

    except ValidationError as error:
        raise ValueError(
            f"Invalid level configuration in {path}:\n{error}"
        ) from error
