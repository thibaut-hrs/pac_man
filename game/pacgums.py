import pygame
import random

from visualization.primitives import draw_circle


class PacgumManager:
    """Manage the generation, collection and rendering of pacgums.

    Generates normal pacgums randomly across accessible maze cells and
    places super pacgums in the four corners of the maze.
    """
    def __init__(
        self,
        maze: list[list[int]],
        player_start: tuple[int, int],
        ratio: float = 0.5
    ) -> None:
        """Initialize the pacgum manager and generate the collectibles.

        Args:
            maze: Two-dimensional maze representation.
            player_start: Initial player position as a (row, column) tuple.
            ratio: Probability of placing a normal pacgum in an eligible cell.
        """
        self.pacgums: set[tuple[int, int]] = set()
        self.super_pacgums: set[tuple[int, int]] = set()
        self.ratio = ratio
        self.generate(maze, player_start)

    def get_corners(
        self,
        maze: list[list[int]],
    ) -> set[tuple[int, int]]:
        """Retrieve the four corner positions of the maze.

        Args:
            maze: Two-dimensional maze representation.

        Returns:
            Set of corner positions represented as (row, column) tuples.
        """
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
        """Generate normal and super pacgums throughout the maze.

        Super pacgums are placed in the four corners. Normal pacgums are
        randomly distributed across accessible cells, excluding the player's
        starting position and the corner positions.

        Args:
            maze: Two-dimensional maze representation.
            player_start: Initial player position as a (row, column) tuple.
        """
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
        """Collect a pacgum at the player's current position.

        Super pacgums are checked before normal pacgums.

        Args:
            player_position: Player position as a (row, column) tuple.

        Returns:
            "super" if a super pacgum was collected, "normal" if a normal
            pacgum was collected, or None if no pacgum was present.
        """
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
        """Draw all remaining pacgums on the screen.

        Normal pacgums are rendered as small white circles, while super
        pacgums are rendered as larger yellow circles.

        Args:
            screen: Pygame surface on which the pacgums are drawn.
            cell_size: Size of one maze cell in pixels.
            offset_x: Horizontal offset of the maze on the screen.
            offset_y: Vertical offset of the maze on the screen.
        """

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
