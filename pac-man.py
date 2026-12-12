import json
from pydantic import ValidationError
from sys import stderr

from get_data.parsing_config import parsing_config
from visualization.visualization import main_visual


if __name__ == "__main__":
    try:
        basic_data = parsing_config()
        main_visual(basic_data)
    except (EOFError, KeyboardInterrupt):
        print("Programm interrupted by user", file=stderr)
    except (
        json.JSONDecodeError, FileNotFoundError,
        ValidationError, TypeError, ValueError
    ) as e:
        print(f"Configuration error: {e}", file=stderr)
    except Exception as e:
        print(f"Unknown error: {e}", file=stderr)
