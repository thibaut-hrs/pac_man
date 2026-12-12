import random
import sys
from mazegenerator import MazeGenerator


def init_maze(
    size: tuple[int, int],
    seed: int = 0
) -> list[list[int]]:
    """Generate a maze using the assigned MazeGenerator package.

    Args:
        size: Width and height of the maze.
        seed: Random seed used for maze generation.

    Returns:
        The generated maze as a matrix of integers.
    """
    random_state = random.getstate()

    try:
        generator = MazeGenerator(
            size=size,
            perfect=False,
            seed=seed
        )
        maze: list[list[int]] = generator.maze
        return maze

    except Exception as e:
        print(f"Error during generating a maze: {e}", file=sys.stderr)
        sys.exit(1)

    finally:
        random.setstate(random_state)
