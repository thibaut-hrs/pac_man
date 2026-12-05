from abc import ABC, abstractmethod
from visualization.visual_data import ScreenLayout
from collections import deque
import random
import pygame
from visualization.primitives import draw_circle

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

        self.direction: str | None = None
        self.facing_direction = "RIGHT"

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
                if (0 <= nx < self.map_width and 0 <= ny < self.map_height
                        and (self.maze[self.row][self.col] & code) == 0
                        and forbidden_dir != dir):
                    return dir

        moves = [(0, -1, 1, 'UP'), (1, 0, 2, 'RIGHT'),
                 (0, 1, 4, 'DOWN'), (-1, 0, 8, 'LEFT')]
        opposites = {'UP': 'DOWN', 'DOWN': 'UP', 'LEFT': 'RIGHT', 'RIGHT': 'LEFT'}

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
                if (0 <= nx < self.map_width and 0 <= ny < self.map_height
                        and (self.maze[row][col] & code) == 0
                        and (nx, ny) not in prev):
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


    def update(
        self,
        target_x: int,
        target_y: int,
        delta_time: float,
    ) -> None:
        """Update the ghost state and movement."""

        # Determine target and speed depending on ghost state
        if self.eaten:
            target_x = self.start_col
            target_y = self.start_row
            speed = 6

        elif self.frightened:
            target_x = random.choice(range(self.map_width))
            target_y = random.choice(range(self.map_height))
            speed = 2

        else:
            speed = self.speed

        target_x, target_y = self.get_target(target_x, target_y)

        # Choose an initial direction if necessary
        if self.direction is None:
            self.direction = self.get_direction(target_x, target_y)
            self.facing_direction = self.direction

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

                # Choose a new direction at the cell center
                self.direction = self.get_direction(target_x, target_y)
                self.facing_direction = self.direction

                distance = self.get_distance_to_next_center()

            step = min(remaining_distance, distance, 0.5)
            self.move_distance(step)
            remaining_distance -= step

        # Check if the ghost has returned to its starting position
        if self.eaten:
            if self.start_col == self.col and self.start_row == self.row:
                self.eaten = False


    def draw(
        self,
        screen: pygame.Surface,
        layout: ScreenLayout,
    ) -> None:
        """Draw the ghost on the screen."""

        if self.eaten:
            color = self.color
            radius = int(layout.cell_size * 0.35) - 5

        elif self.frightened:
            color = (135, 206, 235)
            radius = int(layout.cell_size * 0.35)

        else:
            color = self.color
            radius = int(layout.cell_size * 0.35)

        center_x = int(layout.offset_x + self.x * layout.cell_size)
        center_y = int(layout.offset_y + self.y * layout.cell_size)

        draw_circle(
            screen,
            center_x,
            center_y,
            max(0, radius),
            color
        )


class RedGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, col=len(maze[1]) - 2, row=len(maze) - 1, color=(255, 0, 0), speed = 2.5)


class BlueGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, col=1, row=0, color=(0, 0, 255), speed = 3.0)


class PinkGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, col=0, row=len(maze) - 2, color=(255, 192, 203), speed = 2.7)


class OrangeGhost(Ghost):
    def __init__(self, maze) -> None:
        super().__init__(maze, col=len(maze[0]) - 1, row=1, color=(255, 165, 0), speed = 3.3)