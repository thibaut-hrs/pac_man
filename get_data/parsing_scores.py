from utils.resource_path import get_base_path
from pathlib import Path
import json
import sys


def get_scores(file: Path) -> list[tuple[str, int, int]]:
    """Load and sort the saved high scores.

    The function reads the high-score JSON file, ignores comment lines
    and sorts the entries by score in descending order.

    Returns:
        A list of high-score entries. Each entry contains a player name,
        a score and the last level played, ordered from highest to lowest
        score.

        Returns an empty list if the file cannot be read or contains
        invalid JSON.
    """
    scores_data = []
    try:
        file = get_base_path() / f"data/{file}"
        with open(file, "r") as f:
            lines = f.readlines()
        clean_lines = [
            line for line in lines if not line.strip().startswith(("#", "//"))
        ]
        if clean_lines:
            parsed = json.loads("".join(clean_lines))
            scores_data = [
                entry
                for entry in parsed
                if len(entry) == 3
                and isinstance(entry[0], str)
                and isinstance(entry[1], int)
                and entry[1] >= 0
                and isinstance(entry[2], int)
                and entry[2] >= 0
            ]
    except (json.JSONDecodeError, FileNotFoundError,
            PermissionError, TypeError) as e:
        print(f"File Error: {e}")

    sorted_scores = sorted(scores_data, key=lambda x: x[1], reverse=True)
    return sorted_scores


def push_scores(scores: list[tuple[str, int, int]], score_file: Path) -> None:
    """Save the high scores to the JSON file.

    The output path depends on the execution environment:
    - In a PyInstaller executable, the file is saved relative to the
      executable directory.
    - During development, the file is saved relative to the project
      base directory.

    The parent directory is created if it does not already exist.

    Args:
        scores: High-score entries to save. Each entry contains a player
            name, a score and the last level played.
        score_file: Path of file where all scores are stocked
    """
    try:
        if getattr(sys, "frozen", False):
            base_dir = Path(sys.executable).resolve().parent
        else:
            base_dir = get_base_path()
        file = base_dir / "data" / score_file
        file.parent.mkdir(parents=True, exist_ok=True)
        with open(file, "w") as f:
            json.dump(scores, f, indent=4)
    except (FileNotFoundError, PermissionError) as e:
        print(f"File Error: {e}")
