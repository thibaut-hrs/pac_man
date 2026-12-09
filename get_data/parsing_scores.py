import json


def get_scores() -> list[tuple[str, int, int]]:
    scores_data = []
    try:
        with open("data/high_score.json", "r") as f:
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
        with open("data/high_score.json", "w") as f:
            json.dump(scores, f, indent=4)
    except (FileNotFoundError, PermissionError) as e:
        print(f"File Error: {e}")
