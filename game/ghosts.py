from abc import ABC, abstractmethod
from visualization.visual_data import ScreenLayout
from collections import deque
import pygame

class Ghost(ABC):
    def __init__(self, maze, col, row, color, speed, target_offset) -> None:
        self.map_width = len(maze[0])
        self.map_height = len(maze)
        self.maze = maze

        self.col = col
        self.row = row

        self.x = float(self.col) + 0.5
        self.y = float(self.row) + 0.5

        self.color = color
        self.speed = speed

        self.direction = ""
        self.target_offset = target_offset

    def get_target(self, target_x, target_y) -> tuple[int, int]:
        dx, dy = self.target_offset
        target_x = max(0, min(target_x + dx, self.map_width - 1))
        target_y = max(0, min(target_y + dy, self.map_height - 1))
        return (target_x, target_y)

    def get_direction(self, target_x: int, target_y: int) -> str | None:
        moves = [(0, -1, 1, 'UP'), (1, 0, 2, 'RIGHT'),
                 (0, 1, 4, 'DOWN'), (-1, 0, 8, 'LEFT')]
        start = (self.col, self.row)
        goal = (target_x, target_y)

        prev: dict = {start: None}
        queue = deque([start])
        
        while queue:
            col, row = queue.popleft()
            if (col, row) == goal:
                break
            for dx, dy, code, dir in moves:
                nx, ny = col + dx, row + dy
                if (0 <= nx < self.map_width and 0 <= ny < self.map_height
                        and (self.maze[row][col] & code) == 0
                        and (nx, ny) not in prev):
                    prev[(nx, ny)] = ((col, row), dir)
                    queue.append((nx, ny))

        if goal not in prev:
            return None

        directions = []
        cur = goal
        while prev[cur] is not None:
            parent, dir = prev[cur]
            directions.append(dir)
            cur = parent

        return directions[-1] if directions else None

    def get_distance_to_next_center(self) -> float:
        if self.direction == "UP":
            return self.y - (self.row - 0.5)

        if self.direction == "DOWN":
            return (self.row + 1.5) - self.y

        if self.direction == "LEFT":
            return self.x - (self.col - 0.5)

        if self.direction == "RIGHT":
            return (self.col + 1.5) - self.x

        return 0.0

    def move_distance(self, distance: float) -> None:
        if self.direction == "UP":
            self.y -= distance
        elif self.direction == "DOWN":
            self.y += distance
        elif self.direction == "LEFT":
            self.x -= distance
        elif self.direction == "RIGHT":
            self.x += distance


    def update(self, target_x, target_y, delta_time):
        target_x, target_y = self.get_target(target_x, target_y)

        if not self.direction:
            direction = self.get_direction(target_x, target_y)
            if direction:
                self.direction = direction
            else:
                self.direction = ""
                return

        remaining_distance = self.speed * delta_time

        while remaining_distance > 0:
            if not self.direction:
                break

            distance = self.get_distance_to_next_center()

            if distance <= 0:
                if self.direction == 'UP':
                    self.row -= 1
                elif self.direction == 'DOWN':
                    self.row += 1
                elif self.direction == 'RIGHT':
                    self.col += 1
                elif self.direction == 'LEFT':
                    self.col -= 1

                direction = self.get_direction(target_x, target_y)
                if direction:
                    self.direction = direction
                else:
                    self.direction = ""
                    break

                distance = self.get_distance_to_next_center()

            step = min(remaining_distance, distance, 0.5)
            self.move_distance(step)
            remaining_distance -= step

    def draw(
        self,
        screen: pygame.Surface,
        layout: ScreenLayout,
        target_x: int,
        target_y: int,
        delta_time: float
    ) -> None:
        self.update(target_x, target_y, delta_time)
        center_x = layout.offset_x + self.x * layout.cell_size
        center_y = layout.offset_y + self.y * layout.cell_size

        radius = int(layout.cell_size * 0.35)

        pygame.draw.circle(
            screen,
            self.color,
            (int(center_x), int(center_y)),
            radius,
        )


class RedGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, col=len(maze[1]) - 2, row=len(maze) - 1, color=(255, 0, 0), speed = 3.0, target_offset=(0, 0))


class BlueGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, col=1, row=0, color=(0, 0, 255), speed = 3.0, target_offset=(2, 0))


class GreenGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, col=0, row=len(maze) - 2, color=(0, 255, 0), speed = 4.0, target_offset=(2, 2))


class YellowGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, col=len(maze[0]) - 1, row=1, color=(255, 255, 10), speed = 4.0, target_offset=(5, 5))