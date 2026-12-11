from utils.resource_path import get_base_path
from pathlib import Path
import json
import sys


def get_scores() -> list[tuple[str, int, int]]:
    scores_data = []
    try:
        file = get_base_path() / "data/high_score.json"
        with open(file, "r") as f:
            lines = f.readlines()
        clean_lines = [
            line for line in lines if not line.strip().startswith(("#", "//"))
        ]
        if clean_lines:
            scores_data = json.loads("".join(clean_lines))
    except (json.JSONDecodeError, FileNotFoundError, PermissionError) as e:
        print(f"File Error: {e}")

    sorted_scores = sorted(scores_data, key=lambda x: x[1], reverse=True)
    return sorted_scores


def push_scores(scores: list[tuple[str, int, int]]) -> None:
    try:
        if getattr(sys, "frozen", False):
            base_dir = Path(sys.executable).resolve().parent
        else:
            base_dir = get_base_path()
        file = base_dir / "data" / "high_score.json"
        file.parent.mkdir(parents=True, exist_ok=True)
        with open(file, "w") as f:
            json.dump(scores, f, indent=4)
    except (FileNotFoundError, PermissionError) as e:
        print(f"File Error: {e}")
