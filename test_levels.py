from pathlib import Path
from get_data.parsing_levels import parsing_levels

try:
    levels = parsing_levels(
        "levels.json",
        config_directory=Path("."),
    )

    for level in levels.levels:
        print(level)
except Exception as e:
    print(f"Error: {e}")