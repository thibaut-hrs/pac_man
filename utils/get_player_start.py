def get_player_start(maze: list[list[int]]) -> tuple[int, int]:
    """Compute the starting grid coordinates near the center of the maze.

    Args:
        maze: Two-dimensional grid of integers representing the maze.

    Returns:
        A (row, col) tuple with the starting coordinates.
    """

    center_row = len(maze) // 2
    if len(maze) % 2 == 0:
        center_row -= 1

    center_col = len(maze[0]) // 2
    if len(maze[0]) % 2 == 0:
        center_col -= 1

    return center_row, center_col
