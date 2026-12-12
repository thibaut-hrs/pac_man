
import pygame
from collections import deque
from typing import Deque
import random

from game.animation import SpriteAnimator
from visualization.primitives import scale_image
from utils.check_wall import (
    _has_N_wall,
    _has_E_wall,
    _has_S_wall,
    _has_W_wall,
)


class Bat:
    """Represent a bat moving through the maze while avoiding the player.

    The bat moves independently from the ghosts and uses a pathfinding
    strategy to maximize its distance from the player's position.

    Attributes:
        maze: Two-dimensional maze representation.
        map_width: Number of columns in the maze.
        map_height: Number of rows in the maze.
        row: Current logical row of the bat.
        col: Current logical column of the bat.
        x: Current horizontal position in maze coordinates.
        y: Current vertical position in maze coordinates.
        speed: Movement speed in maze cells per second.
        direction: Current movement direction.
        facing_direction: Direction in which the bat is facing.
        sprites: Animation frames available for each direction.
        animator: Sprite animator managing the bat's animations.
        scaled_sprites: Cache storing scaled sprites for different sizes.
    """

    def __init__(
        self,
        maze: list[list[int]],
        position: tuple[int, int],
        speed: float,
        sprites: dict[str, list[pygame.Surface]],
    ) -> None:
        """Initialize the bat and its animation state.

        Args:
            maze: Two-dimensional maze representation.
            position: Initial position of the bat as a (row, column) tuple.
            speed: Movement speed of the bat in maze cells per second.
            sprites: Animation frames associated with each movement direction.

        Raises:
            ValueError: If the initial speed is not positive.
        """
        if speed <= 0:
            raise ValueError("Bat speed must be positive")

        self.maze = maze

        self.map_width = len(maze[0])
        self.map_height = len(maze)

        self.row, self.col = position

        self.x = float(self.col) + 0.5
        self.y = float(self.row) + 0.5

        self.speed = speed

        self.direction: str | None = None
        self.facing_direction = "RIGHT"
        self.must_choose_direction = True

        self.recent_positions: Deque[tuple[int, int]] = deque(maxlen=10)

        self.sprites = sprites

        self.animator = SpriteAnimator(
            self.sprites,
            frame_duration=0.15,
            animation_type="simple",
        )

        self.animator.update(
            animation_name=self.facing_direction,
            moving=False,
            delta_time=0.0,
        )

        self.scaled_sprites: dict[
            tuple[str, int, int],
            pygame.Surface
        ] = {}

    def can_move(
        self,
        row: int,
        col: int,
        direction: str,
    ) -> bool:
        """Check whether the bat can move in a given direction.

        The movement is considered possible if the current cell has no wall
        in the requested direction and the cell is within the maze boundaries.

        Args:
            row: Row index of the current cell.
            col: Column index of the current cell.
            direction: Direction to check ("UP", "DOWN", "LEFT" or "RIGHT").

        Returns:
            True if movement is possible, False otherwise.
        """
        if not (0 <= row < self.map_height):
            return False

        if not (0 <= col < self.map_width):
            return False

        cell = self.maze[row][col]

        if direction == "UP":
            return not _has_N_wall(cell)

        if direction == "DOWN":
            return not _has_S_wall(cell)

        if direction == "LEFT":
            return not _has_W_wall(cell)

        if direction == "RIGHT":
            return not _has_E_wall(cell)

        return False

    def get_distance_to_next_center(self) -> float:
        """Calculate the distance to the next cell center.

        Returns:
            Distance to the next cell center in maze coordinates.
            Returns 0.0 if no direction is currently selected.
        """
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
        """Move the bat by the specified distance in its current direction.

        Args:
            distance: Distance to move in maze coordinates.
        """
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
        player_position: tuple[int, int],
        delta_time: float,
    ) -> None:
        """Update the bat position and animation.

        The bat chooses a new direction whenever it reaches the center
        of a cell. Movement is performed using the elapsed time since
        the previous frame.

        Args:
            player_position: Player position as a (row, column) tuple.
            delta_time: Time elapsed since the previous frame, in seconds.
        """
        remaining_distance = self.speed * delta_time
        is_moving = False

        while remaining_distance > 0:

            # Choose a direction when reaching a cell center
            if self.must_choose_direction:
                self.direction = self.choose_direction(player_position)

                if self.direction is None:
                    break

                self.facing_direction = self.direction
                self.must_choose_direction = False

            # Stop if movement is blocked
            if (
                self.direction is not None
                and not self.can_move(self.row, self.col, self.direction)
            ):
                self.direction = None
                self.must_choose_direction = True
                break

            distance = self.get_distance_to_next_center()

            if distance <= 0:
                break

            step = min(remaining_distance, distance)

            self.move_distance(step)
            is_moving = True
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

                self.must_choose_direction = True

        # Update bat animation
        self.animator.update(
            animation_name=self.facing_direction,
            moving=is_moving,
            delta_time=delta_time,
        )

    def get_available_directions(
        self,
        row: int,
        col: int,
    ) -> list[tuple[str, int, int]]:
        """Get all accessible neighboring cells from a given position.

        Args:
            row: Row index of the current cell.
            col: Column index of the current cell.

        Returns:
            A list of tuples containing the direction, destination row,
            and destination column for each accessible neighboring cell.
        """
        moves = [
            ("UP", -1, 0),
            ("RIGHT", 0, 1),
            ("DOWN", 1, 0),
            ("LEFT", 0, -1),
        ]

        available_directions = []

        for direction, d_row, d_col in moves:
            if self.can_move(row, col, direction):
                available_directions.append(
                    (direction, row + d_row, col + d_col)
                )

        return available_directions

    def get_distances_from_player(
        self,
        player_position: tuple[int, int],
    ) -> dict[tuple[int, int], int]:
        """Calculate the shortest distance from the player
        to every reachable cell.

        The distances are calculated using breadth-first search (BFS).
        Walls are taken into account to ensure that distances represent
        actual paths through the maze.

        Args:
            player_position: Player position as a (row, column) tuple.

        Returns:
            A dictionary mapping each reachable cell to its distance
            from the player's position.
        """
        distances = {player_position: 0}
        queue = deque([player_position])

        while queue:
            row, col = queue.popleft()

            for direction, next_row, next_col in (
                self.get_available_directions(row, col)
            ):
                next_position = (next_row, next_col)

                if next_position in distances:
                    continue

                distances[next_position] = distances[(row, col)] + 1
                queue.append(next_position)

        return distances

    def get_local_mobility(
        self,
        position: tuple[int, int],
        max_depth: int = 3,
    ) -> int:
        """Count the number of cells reachable within a limited distance.

        A breadth-first search is performed from the given position.
        Only cells located within max_depth steps are counted.

        Args:
            position: Starting position as a (row, column) tuple.
            max_depth: Maximum number of steps explored.

        Returns:
            The number of distinct reachable cells,
                including the starting cell.
        """
        visited = {position}
        queue = deque([(position, 0)])

        while queue:
            (row, col), depth = queue.popleft()

            if depth >= max_depth:
                continue

            for _, next_row, next_col in self.get_available_directions(
                row,
                col,
            ):
                next_position = (next_row, next_col)

                if next_position in visited:
                    continue

                visited.add(next_position)
                queue.append(((next_row, next_col), depth + 1))

        return len(visited)

    def choose_direction(
        self,
        player_position: tuple[int, int],
    ) -> str | None:
        """Choose the direction that maximizes the bat's distance
            from the player.

        The selection is based on BFS distances, the number of available exits
        and local mobility. Recently visited positions and unnecessary
        reversals are avoided whenever possible. Remaining ties are
        resolved randomly.

        Args:
            player_position: Player position as a (row, column) tuple.

        Returns:
            Selected movement direction, or None if no movement is possible.
        """
        available_directions = self.get_available_directions(
            self.row,
            self.col,
        )

        if not available_directions:
            return None

        # Record the current position
        current_position = (self.row, self.col)

        if (
            not self.recent_positions
            or self.recent_positions[-1] != current_position
        ):
            self.recent_positions.append(current_position)

        # Avoid recently visited destinations whenever possible
        recent_directions = [
            move
            for move in available_directions
            if (move[1], move[2]) in self.recent_positions
        ]

        non_recent_directions = [
            move
            for move in available_directions
            if (move[1], move[2]) not in self.recent_positions
        ]

        if non_recent_directions:
            available_directions = non_recent_directions

        elif recent_directions:
            # Prefer the destination visited the longest time ago
            oldest_position = min(
                recent_directions,
                key=lambda move: self.recent_positions.index(
                    (move[1], move[2])
                ),
            )

            oldest_index = self.recent_positions.index(
                (oldest_position[1], oldest_position[2])
            )

            available_directions = [
                move
                for move in recent_directions
                if self.recent_positions.index((move[1], move[2]))
                == oldest_index
            ]

        # Avoid reversing direction when another option is available
        opposites = {
            "UP": "DOWN",
            "DOWN": "UP",
            "LEFT": "RIGHT",
            "RIGHT": "LEFT",
        }

        if self.direction is not None and len(available_directions) > 1:
            forbidden_direction = opposites[self.direction]

            available_directions = [
                move
                for move in available_directions
                if move[0] != forbidden_direction
            ]

        distances = self.get_distances_from_player(player_position)

        # Evaluate each possible destination
        best_score = None
        best_directions = []

        for direction, next_row, next_col in available_directions:
            distance = distances.get((next_row, next_col), -1)

            exits = len(
                self.get_available_directions(next_row, next_col)
            )

            mobility = self.get_local_mobility(
                (next_row, next_col),
            )

            score = distance * 10 + exits * 3 + mobility

            if best_score is None or score > best_score:
                best_score = score
                best_directions = [direction]

            elif score == best_score:
                best_directions.append(direction)

        return random.choice(best_directions)

    def draw(
        self,
        screen: pygame.Surface,
        cell_size: float,
        offset_x: float,
        offset_y: float,
    ) -> None:
        """Draw the bat using its current animation frame.

        The sprite is scaled to fit the maze cell and its position is
        calculated from the bat's continuous coordinates. Scaled sprites
        are cached to avoid repeating the scaling operation.

        Args:
            screen: Pygame surface on which the bat is drawn.
            cell_size: Size of one maze cell in pixels.
            offset_x: Horizontal offset of the maze on the screen.
            offset_y: Vertical offset of the maze on the screen.

        Returns:
            None
        """
        center_x = int(offset_x + self.x * cell_size)
        center_y = int(offset_y + self.y * cell_size)

        sprite_size = int(cell_size * 0.9)

        frame_index = self.animator.current_frame

        cache_key = (
            self.facing_direction,
            frame_index,
            sprite_size,
        )

        if cache_key not in self.scaled_sprites:
            sprite = self.animator.get_current_frame()

            self.scaled_sprites[cache_key] = scale_image(
                sprite,
                sprite_size,
                sprite_size,
            )

        current_sprite = self.scaled_sprites[cache_key]

        sprite_rect = current_sprite.get_rect(
            center=(center_x, center_y)
        )

        screen.blit(current_sprite, sprite_rect)
