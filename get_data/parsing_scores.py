import json


def get_scores() -> list[tuple[str, int, int]]:
    data = {}
    try:
        with open("data/high_score.json", "r") as f:
            lines = f.readlines()
        clean_lines = [
            line for line in lines if not line.strip().startswith(("#", "//"))
        ]
        if clean_lines:
            data = json.loads("".join(clean_lines))
    except (json.JSONDecodeError, FileNotFoundError, PermissionError) as e:
        print(f"File Error: {e}")

    sorted_players = sorted(
        data.items(), 
        key=lambda item: item[1][0], 
        reverse=True
    )

    formatted_scores = [
        (name, stats[0], stats[1]) for name, stats in sorted_players
    ]

    return formatted_scores