from pathlib import Path
from get_data.parsing_levels import parsing_levels
from get_data.parsing_config import parsing_config

try:
    config = parsing_config()

    print(config)
except Exception as e:
    print(f"Error: {e}")