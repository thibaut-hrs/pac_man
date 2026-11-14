def get_player_start(maze: list[list[int]]) -> tuple[int, int]:
    center_row = len(maze) // 2
    if len(maze) % 2 == 0:
        center_row -= 1

    center_col = len(maze[0]) // 2
    if len(maze[0]) % 2 == 0:
        center_col -= 1

    return center_row, center_col
    
