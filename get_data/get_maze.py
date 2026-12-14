import random

from mazegenerator import MazeGenerator


def init_maze(
    size: tuple[int, int],
    seed: int = 0
) -> list[list[int]]:
    """Generate a maze using the MazeGenerator package.

    The random state is restored after generation to avoid modifying
    the global random state used by the rest of the application.

    Args:
        size: Maze dimensions as (width, height).
        seed: Seed used to generate the maze.

    Returns:
        A two-dimensional matrix representing the generated maze.
        Each integer encodes the walls of a cell.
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

    finally:
        random.setstate(random_state)
