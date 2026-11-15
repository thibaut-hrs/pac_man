import pygame

from utils.check_wall import (
    _has_N_wall,
    _has_E_wall,
    _has_S_wall,
    _has_W_wall,
)


class Player:
    def __init__(self, position: tuple[int, int]) -> None:
        self.row, self.col = position

        self.x = float(self.col) + 0.5
        self.y = float(self.row) + 0.5

        self.color = (255, 255, 0)

        self.speed = 4.0

        self.direction = None
        self.next_direction = None

    def get_current_cell(self) -> tuple[int, int]:
        row = int(self.y)
        col = int(self.x)

        return row, col

    def can_move(
        self,
        maze: list[list[int]],
        row: int,
        col: int,
        direction: str,
    ) -> bool:
        if not (0 <= row < len(maze)):
            return False

        if not (0 <= col < len(maze[0])):
            return False

        cell = maze[row][col]

        if direction == "UP":
            return not _has_N_wall(cell)

        if direction == "DOWN":
            return not _has_S_wall(cell)

        if direction == "LEFT":
            return not _has_W_wall(cell)

        if direction == "RIGHT":
            return not _has_E_wall(cell)

        return False

    def move(
        self,
        maze: list[list[int]],
        direction: str,
    ) -> None:
        if not self.can_move(maze, self.row, self.col, direction):
            return

        if direction == "UP":
            self.row -= 1

        elif direction == "DOWN":
            self.row += 1

        elif direction == "LEFT":
            self.col -= 1

        elif direction == "RIGHT":
            self.col += 1

    def update(
        self,
        maze: list[list[int]],
        delta_time: float,
    ) -> None:
        remaining_distance = self.speed * delta_time

        while remaining_distance > 0:
            # Try to change direction at the cell center
            self.try_turn(maze)

            # Stop if movement in the current direction is blocked
            if self.direction is None:
                break

            if not self.can_move(
                maze,
                self.row,
                self.col,
                self.direction,
            ):
                self.direction = None
                break

            # Distance to the next cell center
            if self.direction == "UP":
                distance = self.y - (self.row - 0.5)
            elif self.direction == "DOWN":
                distance = (self.row + 1.5) - self.y
            elif self.direction == "LEFT":
                distance = self.x - (self.col - 0.5)
            else:
                distance = (self.col + 1.5) - self.x

            if distance <= 0:
                break

            step = min(remaining_distance, distance)

            # Move Pac-Man
            if self.direction == "UP":
                self.y -= step
            elif self.direction == "DOWN":
                self.y += step
            elif self.direction == "LEFT":
                self.x -= step
            elif self.direction == "RIGHT":
                self.x += step

            remaining_distance -= step

            # Update logical position when reaching the next cell center
            if step >= distance:
                if self.direction == "UP":
                    self.row -= 1
                elif self.direction == "DOWN":
                    self.row += 1
                elif self.direction == "LEFT":
                    self.col -= 1
                elif self.direction == "RIGHT":
                    self.col += 1

    def handle_input(
        self,
        event: pygame.event.Event,
    ) -> None:
        if event.type != pygame.KEYDOWN:
            return

        if event.key in (pygame.K_UP, pygame.K_w):
            self.next_direction = "UP"

        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.next_direction = "DOWN"

        elif event.key in (pygame.K_LEFT, pygame.K_a):
            self.next_direction = "LEFT"

        elif event.key in (pygame.K_RIGHT, pygame.K_d):
            self.next_direction = "RIGHT"

    def try_turn(self, maze: list[list[int]]) -> bool:
        if self.next_direction is None:
            return False

        # Determine the nearest cell center
        target_col = round(self.x - 0.5)
        target_row = round(self.y - 0.5)

        # Check if Pac-Man is aligned with a cell center
        tolerance = 0.1

        if abs(self.x - (target_col + 0.5)) > tolerance:
            return False

        if abs(self.y - (target_row + 0.5)) > tolerance:
            return False

        can_turn = self.can_move(
            maze,
            target_row,
            target_col,
            self.next_direction,
        )

        if not can_turn:
            return False

        # Synchronize logical and graphical positions
        self.row = target_row
        self.col = target_col

        self.x = target_col + 0.5
        self.y = target_row + 0.5

        self.direction = self.next_direction
        self.next_direction = None

        return True

    def draw(
        self,
        screen: pygame.Surface,
        cell_size: float,
        offset_x: float,
        offset_y: float,
    ) -> None:
        center_x = offset_x + self.x * cell_size
        center_y = offset_y + self.y * cell_size

        radius = int(cell_size * 0.35)

        pygame.draw.circle(
            screen,
            self.color,
            (int(center_x), int(center_y)),
            radius,
        )
