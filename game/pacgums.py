import pygame
import random


class PacgumManager:
    def __init__(
        self,
        maze: list[list[int]],
        player_start: tuple[int, int],
        ratio: float = 0.5
    ) -> None:
        self.pacgums: set[tuple[int, int]] = set()
        self.ratio = ratio
        self.generate(maze, player_start)

    def generate(
        self,
        maze: list[list[int]],
        player_start: tuple[int, int],
    ) -> None:
        for row in range(len(maze)):
            for col in range(len(maze[0])):
                if maze[row][col] == 15:
                    continue

                if (row, col) == player_start:
                    continue

                if random.random() < self.ratio:
                    self.pacgums.add((row, col))


    def collect(self, player_position: tuple[int, int]) -> bool:
        if player_position in self.pacgums:
            self.pacgums.remove(player_position)
            return True

        return False

    def draw(
        self,
        screen: pygame.Surface,
        cell_size: float,
        offset_x: float,
        offset_y: float,
    ) -> None:
        for row, col in self.pacgums:
            center_x = offset_x + (col + 0.5) * cell_size
            center_y = offset_y + (row + 0.5) * cell_size

            pygame.draw.circle(
                screen,
                (255, 255, 255),
                (int(center_x), int(center_y)),
                max(2, int(cell_size * 0.08)),
            )
