import pygame
import random

from visualization.primitives import draw_circle


class PacgumManager:
    def __init__(
        self,
        maze: list[list[int]],
        player_start: tuple[int, int],
        ratio: float = 0.5
    ) -> None:
        self.pacgums: set[tuple[int, int]] = set()
        self.super_pacgums: set[tuple[int, int]] = set()
        self.ratio = ratio
        self.generate(maze, player_start)

    def get_corners(
        self,
        maze: list[list[int]],
    ) -> set[tuple[int, int]]:
        last_row = len(maze) - 1
        last_col = len(maze[0]) - 1

        return {
            (0, 0),
            (0, last_col),
            (last_row, 0),
            (last_row, last_col),
        }

    def generate(
        self,
        maze: list[list[int]],
        player_start: tuple[int, int],
    ) -> None:
        corners = self.get_corners(maze)

        self.super_pacgums = corners

        for row in range(len(maze)):
            for col in range(len(maze[0])):
                position = (row, col)

                if maze[row][col] == 15:
                    continue

                if position == player_start:
                    continue

                if position in corners:
                    continue

                if random.random() < self.ratio:
                    self.pacgums.add(position)

    def collect(
        self,
        player_position: tuple[int, int],
    ) -> str | None:
        if player_position in self.super_pacgums:
            self.super_pacgums.remove(player_position)
            return "super"

        if player_position in self.pacgums:
            self.pacgums.remove(player_position)
            return "normal"

        return None

    def draw(
        self,
        screen: pygame.Surface,
        cell_size: float,
        offset_x: float,
        offset_y: float,
    ) -> None:
        """Draw all pacgums on the screen."""

        # Draw normal pacgums
        for row, col in self.pacgums:
            center_x = int(offset_x + (col + 0.5) * cell_size)
            center_y = int(offset_y + (row + 0.5) * cell_size)

            draw_circle(
                screen,
                center_x,
                center_y,
                max(2, int(cell_size * 0.08)),
                (255, 255, 255)
            )

        # Draw super pacgums
        for row, col in self.super_pacgums:
            center_x = int(offset_x + (col + 0.5) * cell_size)
            center_y = int(offset_y + (row + 0.5) * cell_size)

            draw_circle(
                screen,
                center_x,
                center_y,
                max(4, int(cell_size * 0.20)),
                (255, 194, 41)
            )
