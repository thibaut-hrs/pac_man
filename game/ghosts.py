from abc import ABC, abstractmethod
from visualization.visual_data import ScreenLayout
from collections import deque
import random
import pygame


class Ghost(ABC):
    def __init__(self, maze, col, row, color, speed) -> None:
        self.map_width = len(maze[0])
        self.map_height = len(maze)
        self.maze = maze

        self.start_col = col
        self.start_row = row

        self.col = col
        self.row = row

        self.x = float(self.col) + 0.5
        self.y = float(self.row) + 0.5

        self.color = color
        self.speed = speed

        self.direction = ""

        self.eaten = False
        self.frightened = False

    def get_target(self, target_x, target_y) -> tuple[int, int]:
        target_x = max(0, min(target_x, self.map_width - 1))
        target_y = max(0, min(target_y, self.map_height - 1))
        return (target_x, target_y)

    def get_direction(self, target_x: int, target_y: int) -> str:

        def get_fist_possible(moves, forbidden_dir) -> str:
            for dx, dy, code, dir in moves:
                nx, ny = self.col + dx, self.row + dy
                if (
                    0 <= nx < self.map_width
                    and 0 <= ny < self.map_height
                    and (self.maze[self.row][self.col] & code) == 0
                    and forbidden_dir != dir
                ):
                    return dir

        moves = [
            (0, -1, 1, "UP"),
            (1, 0, 2, "RIGHT"),
            (0, 1, 4, "DOWN"),
            (-1, 0, 8, "LEFT"),
        ]
        opposites = {"UP": "DOWN", "DOWN": "UP", "LEFT": "RIGHT", "RIGHT": "LEFT"}

        start = (self.col, self.row)
        goal = (target_x, target_y)

        forbidden_dir = opposites.get(self.direction)

        if start == goal:
            return get_fist_possible(moves, forbidden_dir)

        prev: dict = {start: None}
        queue = deque([start])

        while queue:
            col, row = queue.popleft()
            if (col, row) == goal:
                break
            for dx, dy, code, dir in moves:
                nx, ny = col + dx, row + dy
                if (col, row) == start and dir == forbidden_dir:
                    continue
                if (
                    0 <= nx < self.map_width
                    and 0 <= ny < self.map_height
                    and (self.maze[row][col] & code) == 0
                    and (nx, ny) not in prev
                ):
                    prev[(nx, ny)] = ((col, row), dir)
                    queue.append((nx, ny))

        if goal not in prev:
            return get_fist_possible(moves, forbidden_dir)

        directions = []
        cur = goal
        while prev[cur] is not None:
            parent, dir = prev[cur]
            directions.append(dir)
            cur = parent

        return directions[-1]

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

    def update(self, target_x, target_y, delta_time, speed):
        target_x, target_y = self.get_target(target_x, target_y)

        if not self.direction:
            self.direction = self.get_direction(target_x, target_y)

        remaining_distance = speed * delta_time

        while remaining_distance > 0:
            distance = self.get_distance_to_next_center()

            if distance <= 0:
                if self.direction == "UP":
                    self.row -= 1
                elif self.direction == "DOWN":
                    self.row += 1
                elif self.direction == "RIGHT":
                    self.col += 1
                elif self.direction == "LEFT":
                    self.col -= 1

                self.x = float(self.col) + 0.5
                self.y = float(self.row) + 0.5

                self.direction = self.get_direction(target_x, target_y)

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
        delta_time: float,
        freeze: bool
    ) -> None:
        color = self.color
        radius = int(layout.cell_size * 0.35)
        if freeze:
            center_x = layout.offset_x + (float(self.start_col) + 0.5) * layout.cell_size
            center_y = layout.offset_y + (float(self.start_row) + 0.5) * layout.cell_size
            pygame.draw.circle(screen, color, (int(center_x), int(center_y)), radius)
            return
        if self.eaten:
            self.update(self.start_col, self.start_row, delta_time, 6)
            radius = int(layout.cell_size * 0.35) - 5
            if self.start_col == self.col and self.start_row == self.row:
                self.eaten = False
        elif not self.frightened:
            self.update(target_x, target_y, delta_time, self.speed)
        else:
            self.update(
                random.choice(range(self.map_width)),
                random.choice(range(self.map_width)),
                delta_time,
                2,
            )
            color = (135, 206, 235)

        center_x = layout.offset_x + self.x * layout.cell_size
        center_y = layout.offset_y + self.y * layout.cell_size
        pygame.draw.circle(screen, color, (int(center_x), int(center_y)), radius)


class RedGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(
            maze, col=len(maze[1]) - 2, row=len(maze) - 1, color=(255, 0, 0), speed=2.5
        )


class BlueGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, col=1, row=0, color=(0, 0, 255), speed=3.0)


class PinkGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(
            maze, col=0, row=len(maze) - 2, color=(255, 192, 203), speed=2.7
        )


class OrangeGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(
            maze, col=len(maze[0]) - 1, row=1, color=(255, 165, 0), speed=3.3
        )
