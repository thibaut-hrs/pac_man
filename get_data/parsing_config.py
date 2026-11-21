from pydantic import BaseModel, model_validator, ValidationError
from typing import Any
from pathlib import Path
import sys
import json


class BasicData(BaseModel):
    highscore_filename: Path = Path("score.json")
    levels: list[int] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    level_size: tuple[int, int] = (25, 25)
    lives: int = 3
    pacgum: int = 42
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    seed: int = 42
    level_max_time: int = 90

    @model_validator(mode="before")
    @classmethod
    def handle_missing_or_invalid(cls, values: Any) -> Any:
        if not isinstance(values, dict):
            return values

        defaults = {
            "highscore_filename": Path("score.json"),
            "levels": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            "level_size": [25, 25],
            "lives": 3,
            "pacgum": 42,
            "points_per_pacgum": 10,
            "points_per_super_pacgum": 50,
            "points_per_ghost": 200,
            "seed": 42,
            "level_max_time": 90,
        }

        positive_int_fields = {
            "lives",
            "pacgum",
            "points_per_pacgum",
            "points_per_super_pacgum",
            "points_per_ghost",
            "seed",
            "level_max_time",
        }

        for field, default_val in defaults.items():
            if field not in values:
                print(f"Warning: Missing field '{field}'. Using default: {default_val}")
                values[field] = default_val
            else:
                val = values[field]
                if field == "level_size":
                    for nbr in val:
                        if not isinstance(nbr, int) or nbr <= 0:
                            print(
                                f"Warning: Invalid value for '{field}' ({val}). Clamping to default: {default_val}"
                            )
                            values[field] = default_val
                if field in positive_int_fields:
                    if not isinstance(val, int) or val <= 0:
                        print(
                            f"Warning: Invalid value for '{field}' ({val}). Clamping to default: {default_val}"
                        )
                        values[field] = default_val

        return values


def parsing_config() -> BasicData:
    if len(sys.argv) != 2:
        raise ValueError(f"There should be exactly two argument")
    if not sys.argv[1].endswith(".json"):
        raise ValueError(f"The argument should be a json file!")

    try:
        with open(sys.argv[1], "r") as f:
            lines = f.readlines()
        clean_lines = [
            line for line in lines if not line.strip().startswith(("#", "//"))
        ]
        data = json.loads("".join(clean_lines))

        return BasicData(**data)
    except ValidationError as e:
        print(f"Critical Validation Error: {e}")
        return BasicData()

    except (json.JSONDecodeError, FileNotFoundError) as e:
        print(f"File Error: {e}")
        sys.exit(1)
