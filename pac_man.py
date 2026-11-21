from get_data.parsing_config import parsing_config
from get_data.get_maze import init_maze
from visualization.visualization import main_visual
import json
from pydantic import ValidationError


if __name__ == "__main__":
    print("PAC MAN IS RUNNING")
    try:
        basic_data = parsing_config()
        maze = init_maze(basic_data.level_size)
        main_visual(maze, basic_data)
    except (
        json.JSONDecodeError,
        FileNotFoundError,
        ValidationError,
        TypeError,
        ValueError,
        Exception,
    ) as e:
        print(f"Error: {e}")
