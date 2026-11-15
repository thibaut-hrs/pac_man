from abc import ABC, abstractmethod
from visualization.visual_data import ScreenLayout
from collections import deque
import pygame

class Ghost(ABC):
    def __init__(self, maze, start_x, start_y, color, speed) -> None:
        self.map_width = len(maze[0])
        self.map_height = len(maze)
        self.maze = maze
        self.x = start_x
        self.y = start_y
        self.path = ""
        self.color = color
        self.speed = speed

    def get_way(self, target_x: int, target_y: int) -> str | None:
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

    def update(self, target_x, target_y):
        target_x, target_y = self.get_target(target_x, target_y)
        path = self.get_way(target_x, target_y)
        
        if path:
            self.path = path
    
        if self.path:
            next_step = self.path[0]
            
            if next_step == 'N':
                self.y -= 1
            elif next_step == 'S':
                self.y += 1
            elif next_step == 'E':
                self.x += 1
            elif next_step == 'W':
                self.x -= 1
                
            self.path = self.path[1:]

    def draw(
        self,
        screen: pygame.Surface,
        layout: ScreenLayout,
        target_x: int,
        target_y: int
    ) -> None:
        self.update(target_x, target_y)
        center_x = layout.offset_x + (self.x + 0.5) * layout.cell_size
        center_y = layout.offset_y + (self.y + 0.5) * layout.cell_size

        radius = int(layout.cell_size * 0.35)

        pygame.draw.circle(
            screen,
            self.color,
            (int(center_x), int(center_y)),
            radius,
        )



class RedGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, start_x=len(maze) - 2, start_y=len(maze) - 1, color=(255, 0, 0), speed = 4.0)

    def get_target(self, player_x, player_y) -> tuple[int, int]:
        return (player_x, player_y)








class BlueGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, start_x=1, start_y=0, color=(0, 0, 255), speed = 3.0)

    def get_target(self, player_x, player_y) -> tuple[int, int]:
        return (player_x + 2, player_y)


class GreenGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, start_x=0, start_y=len(maze[0]) - 2, color=(0, 255, 0), speed = 4.0)

    def get_target(self, player_x, player_y) -> tuple[int, int]:
        return (player_x + 2, player_y + 2)


class YellowGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, start_x=len(maze) - 1, start_y=1, color=(255, 255, 10), speed = 4.0)

    def get_target(self, player_x, player_y) -> tuple[int, int]:
        return (player_x + 5, player_y + 5)