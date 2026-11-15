from abc import ABC, abstractmethod
from collections import deque


class Ghost(ABC):
    def __init__(self, maze, start_x, start_y) -> None:
        self.map_width = len(maze[0])
        self.map_height = len(maze)
        self.maze = maze
        self.x = start_x
        self.y = start_y
        self.path = ""

    def get_way(self, target_x, target_y) -> str | None:
        moves = [(0, -1, 1, 'N'), (1, 0, 2, 'E'),
                 (0, 1, 4, 'S'), (-1, 0, 8, 'W')]
        start = (self.x, self.y)
        goal = (target_x, target_y)

        prev: dict = {start: None}
        queue = deque([start])
        
        while queue:
            x, y = queue.popleft()
            if (x, y) == goal:
                break
            for dx, dy, code, letter in moves:
                nx, ny = x + dx, y + dy
                if (0 <= nx < self.map_width and 0 <= ny < self.map_height
                        and (self.maze[y][x] & code) == 0
                        and (nx, ny) not in prev):
                    prev[(nx, ny)] = ((x, y), letter)
                    queue.append((nx, ny))
                    
        if goal not in prev:
            return None

        letters = []
        cur = goal
        while prev[cur] is not None:
            parent, letter = prev[cur]
            letters.append(letter)
            cur = parent
        
        return ''.join(reversed(letters))

    @abstractmethod
    def get_target(self, player_x, player_y) -> tuple[int, int]:
        pass

    def update(self, player_x, player_y):
        target_x, target_y = self.get_target(player_x, player_y)
        path = self.get_way(target_x, target_y)
        if path:
            self.path = path


class RedGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, start_x=0, start_y=len(maze) - 1)

    def get_target(self, player_x, player_y) -> tuple[int, int]:
        return (player_x, player_y)








class BlueGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, start_x=0, start_y=0)

    def get_target(self, player_x, player_y) -> tuple[int, int]:
        return (player_x + 2, player_y)


class GreenGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, start_x=0, start_y=len(maze[0] - 2))

    def get_target(self, player_x, player_y) -> tuple[int, int]:
        return (player_x + 2, player_y)


class YellowGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, start_x=len(maze) - 1, start_y=0)

    def get_target(self, player_x, player_y) -> tuple[int, int]:
        return (player_x + 2, player_y)