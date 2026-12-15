import pygame

from game.animation import SpriteAnimator
from visualization.primitives import scale_image

from utils.check_wall import (
    _has_N_wall,
    _has_E_wall,
    _has_S_wall,
    _has_W_wall,
)


class Player:
    """Represent the player character and manage its movement.

    Handles keyboard input, maze collision detection, movement between
    cell centers and animation updates.
    """
    def __init__(
        self, position: tuple[int, int],
        lives: float,
        speed: float,
        assets: dict[str, list[pygame.Surface]]
    ) -> None:
        """Initialize the player position, lives, speed and animation.

        Args:
            position: Initial position as a (row, column) tuple.
            lives: Initial number of player lives.
            speed: Movement speed in maze cells per second.
            assets: Animation frames available for each movement direction.
        """
        self.row, self.col = position

        self.x = float(self.col) + 0.5
        self.y = float(self.row) + 0.5

        self.color = (255, 255, 0)

        self.speed = speed
        if self.speed >= 15:
            self.speed = 15
            print("Warning: pac-man speed was set to 15")

        self.direction: str | None = None
        self.next_direction: str | None = None
        self.facing_direction: str = "RIGHT"

        self.lives = lives

        self.sprites = assets

        self.animator = SpriteAnimator(
            self.sprites,
            frame_duration=0.12,
            animation_type="pingpong"
        )

        self.animator.update(
            animation_name=self.facing_direction,
            moving=False,
            delta_time=0.0,
        )

        # Initialize the default animation
        self.scaled_sprites: dict[
            tuple[str, int, int],
            pygame.Surface
        ] = {}

    def get_current_cell(self) -> tuple[int, int]:
        """Retrieve the maze cell currently occupied by the player.

        The continuous player coordinates are converted to integer cell
        coordinates.

        Returns:
            Current position as a (row, column) tuple.
        """
        row = int(self.y)
        col = int(self.x)

        return row, col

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

    def is_at_cell_center(self) -> bool:
        """Check whether the player is sufficiently close to a cell center.

        A small tolerance is used to account for floating-point movement
        calculations.

        Returns:
            True if the player is within the allowed tolerance of a cell
            center, False otherwise.
        """
        target_col = round(self.x - 0.5)
        target_row = round(self.y - 0.5)

        tolerance = 0.1

        return (
            abs(self.x - (target_col + 0.5)) <= tolerance
            and abs(self.y - (target_row + 0.5)) <= tolerance
        )

    def can_move(
        self,
        maze: list[list[int]],
        row: int,
        col: int,
        direction: str,
    ) -> bool:
        """Check whether movement is possible from a given maze cell.

        The movement is considered possible if the cell is within the maze
        boundaries and has no wall in the requested direction.

        Args:
            maze: Two-dimensional maze representation.
            row: Row index of the current cell.
            col: Column index of the current cell.
            direction: Direction to check ("UP", "DOWN", "LEFT" or "RIGHT").

        Returns:
            True if movement is possible, False otherwise.
        """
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

    def move_distance(self, distance: float) -> None:
        """Move the player by a specified distance in its current direction.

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
        maze: list[list[int]],
        delta_time: float,
    ) -> None:
        """Update the player's position and animation.

        Attempts to change direction at cell centers, checks for walls and
        moves the player according to the elapsed time since the
        previous frame.

        Args:
            maze: Two-dimensional maze representation.
            delta_time: Time elapsed since the previous update, in seconds.
        """
        remaining_distance = self.speed * delta_time
        is_moving = False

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

            distance = self.get_distance_to_next_center()
            if distance <= 0:
                break

            step = min(remaining_distance, distance)

            # Move Pac-Man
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

        # Update Pac-Man animation
        self.animator.update(
            animation_name=self.facing_direction,
            moving=is_moving,
            delta_time=delta_time,
        )

    def handle_input(
        self,
        event: pygame.event.Event,
    ) -> None:
        """Process keyboard input to update the player's requested direction.

        Arrow keys and WASD controls are supported. The requested direction
        is applied later when the player reaches a cell center.

        Args:
            event: Pygame event to process.
        """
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
        """Attempt to change the player's movement direction.

        A turn is only performed when the player is sufficiently close to
        a cell center and the requested direction is not blocked by a wall.

        Args:
            maze: Two-dimensional maze representation.

        Returns:
            True if the player successfully changed direction, False otherwise.
        """
        if self.next_direction is None:
            return False

        if not self.is_at_cell_center():
            return False

        target_col = round(self.x - 0.5)
        target_row = round(self.y - 0.5)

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

        self.facing_direction = self.direction

        return True

    def draw(
        self,
        screen: pygame.Surface,
        cell_size: float,
        offset_x: float,
        offset_y: float,
    ) -> None:
        """Draw the player using its current animation frame.

        The sprite is scaled to fit the maze cell. Scaled sprites are cached
        to avoid repeating the scaling operation.

        Args:
            screen: Pygame surface on which the player is drawn.
            cell_size: Size of one maze cell in pixels.
            offset_x: Horizontal offset of the maze on the screen.
            offset_y: Vertical offset of the maze on the screen.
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
                sprite_size
            )

        current_sprite = self.scaled_sprites[cache_key]

        sprite_rect = current_sprite.get_rect(
            center=(center_x, center_y)
        )

        screen.blit(current_sprite, sprite_rect)
