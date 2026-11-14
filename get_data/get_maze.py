from mazegenerator import MazeGenerator

def init_maze(size: tuple[int, int]) -> list[list[int]]:
    try:
        maze = MazeGenerator(size=size)
        return maze.maze
    except Exception:                       # To change here, I have no idea what catch
        raise Exception("Error to initialize maze")
