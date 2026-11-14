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
        self.color = (255, 255, 0)

    def can_move(
        self,
        maze: list[list[int]],
        direction: str,
    ) -> bool:
        row = self.row
        col = self.col
        cell = maze[row][col]

        if direction == "UP":
            return row > 0 and not _has_N_wall(cell)

        if direction == "DOWN":
            return row < len(maze) - 1 and not _has_S_wall(cell)

        if direction == "LEFT":
            return col > 0 and not _has_W_wall(cell)

        if direction == "RIGHT":
            return col < len(maze[0]) - 1 and not _has_E_wall(cell)

        return False

    def move(
        self,
        maze: list[list[int]],
        direction: str,
    ) -> None:
        if not self.can_move(maze, direction):
            return

        if direction == "UP":
            self.row -= 1

        elif direction == "DOWN":
            self.row += 1

        elif direction == "LEFT":
            self.col -= 1

        elif direction == "RIGHT":
            self.col += 1

    def handle_input(
        self,
        event: pygame.event.Event,
        maze: list[list[int]],
    ) -> None:
        if event.type != pygame.KEYDOWN:
            return

        if event.key in (pygame.K_UP, pygame.K_w):
            self.move(maze, "UP")

        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.move(maze, "DOWN")

        elif event.key in (pygame.K_LEFT, pygame.K_a):
            self.move(maze, "LEFT")

        elif event.key in (pygame.K_RIGHT, pygame.K_d):
            self.move(maze, "RIGHT")

    def draw(
        self,
        screen: pygame.Surface,
        cell_size: float,
        offset_x: float,
        offset_y: float,
    ) -> None:
        center_x = offset_x + (self.col + 0.5) * cell_size
        center_y = offset_y + (self.row + 0.5) * cell_size

        radius = int(cell_size * 0.35)

        pygame.draw.circle(
            screen,
            self.color,
            (int(center_x), int(center_y)),
            radius,
        )
