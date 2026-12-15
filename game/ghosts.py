from abc import ABC
from visualization.visual_data import ScreenLayout
from collections import deque
import random
import pygame
from visualization.primitives import scale_image
from game.animation import SpriteAnimator


class Ghost(ABC):
    """Represent a ghost moving through the maze.

    Handles ghost movement, pathfinding, animation and state transitions
    between chasing, frightened and eaten states.
    """
    def __init__(
        self,
        maze: list[list[int]],
        col: int,
        row: int,
        color: tuple[int, int, int],
        speed: float,
        sprites: dict[str, list[pygame.Surface]]
    ) -> None:
        """Initialize a ghost and its movement and animation states.

        Args:
            maze: Two-dimensional maze representation.
            col: Initial column of the ghost.
            row: Initial row of the ghost.
            color: RGB color associated with the ghost.
            speed: Base movement speed in maze cells per second.
            sprites: Animation frames available for the ghost.
        """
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
        self.base_speed = speed
        self.speed = speed
        if self.speed >= 15:
            self.speed = 15

        self.direction: str | None = None
        self.facing_direction = "RIGHT"

        self.eaten = False
        self.frightened = False
        self.is_chasing = True

        self.frightened_timer = 0.0
        self.frightened_duration = 0.0

        self.collision_grace_timer = 0.0

        self.blink_timer = 0.0
        self.blink_interval = 0.5
        self.blink_white = False

        self.sprites = sprites

        self.animator = SpriteAnimator(
            self.sprites,
            frame_duration=0.15,
            animation_type="simple",
        )

        # Initialize the default animation
        self.animator.update(
            animation_name=self.facing_direction,
            moving=False,
            delta_time=0.0,
        )

        self.scaled_sprites: dict[
            tuple[str, int, int],
            pygame.Surface
        ] = {}

    def get_target(self, target_x: int, target_y: int) -> tuple[int, int]:
        """Clamp a target position to the maze boundaries.

        Args:
            target_x: Target column.
            target_y: Target row.

        Returns:
            Valid target position as a (column, row) tuple.
        """
        target_x = max(0, min(target_x, self.map_width - 1))
        target_y = max(0, min(target_y, self.map_height - 1))
        return (target_x, target_y)

    def get_direction(self, target_x: int, target_y: int) -> str:
        """Determine the first movement direction toward a target position.

        Uses breadth-first search to find a path through the maze. The ghost
        avoids immediately reversing its current direction whenever possible.
        If the target cannot be reached, a valid alternative direction is
        selected.

        Args:
            target_x: Target column.
            target_y: Target row.

        Returns:
            First movement direction toward the target, or a fallback direction
            if no path to the target is available.
        """
        def get_first_possible(
            moves: list[tuple[int, int, int, str]],
            forbidden_dir: str | None
        ) -> str:
            """Find the first valid movement direction
                among the available moves.

            Args:
                moves: Candidate movements represented by horizontal offset,
                    vertical offset, wall bitmask and direction name.
                forbidden_dir: Direction that must be avoided, or None if
                    no direction is forbidden.

            Returns:
                First valid movement direction, or "RIGHT" as a fallback.
            """
            for dx, dy, code, dir in moves:
                nx, ny = self.col + dx, self.row + dy
                if (0 <= nx < self.map_width and 0 <= ny < self.map_height
                        and (self.maze[self.row][self.col] & code) == 0
                        and forbidden_dir != dir):
                    return dir
            return "RIGHT"

        moves = [(0, -1, 1, 'UP'), (1, 0, 2, 'RIGHT'),
                 (0, 1, 4, 'DOWN'), (-1, 0, 8, 'LEFT')]
        opposites = {
            'UP': 'DOWN',
            'DOWN': 'UP',
            'LEFT': 'RIGHT',
            'RIGHT': 'LEFT'
        }

        start = (self.col, self.row)
        goal = (target_x, target_y)

        forbidden_dir: str | None = (
            opposites[self.direction] if self.direction is not None else None
        )

        if start == goal:
            return get_first_possible(moves, forbidden_dir)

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
            return get_first_possible(moves, forbidden_dir)

        directions = []
        cur = goal
        while prev[cur] is not None:
            parent, dir = prev[cur]
            directions.append(dir)
            cur = parent

        return (
            directions[-1] if directions
            else get_first_possible(moves, forbidden_dir)
        )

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

    def set_speed_multiplier(self, multiplier: float) -> None:
        """Apply a multiplier to the ghost's base movement speed.

        Args:
            multiplier: Factor applied to the ghost's base speed.
        """
        self.speed = self.base_speed * multiplier

    def move_distance(self, distance: float) -> None:
        """Move the ghost by a specified distance in its current direction.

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

    def set_frightened(self, duration: float) -> None:
        """Activate the frightened state for a specified duration.

        The ghost stops chasing the player and switches to frightened behavior.
        The state is not changed if the ghost has already been eaten.

        Args:
            duration: Duration of the frightened state in seconds.
        """
        if self.eaten:
            return

        self.frightened = True
        self.is_chasing = False
        self.frightened_duration = duration
        self.frightened_timer = duration

        self.blink_timer = 0.0
        self.blink_white = False

    def update_frightened_blink(self, delta_time: float) -> None:
        """Update the blinking animation of a frightened ghost.

        The blinking frequency increases as the remaining frightened duration
        decreases. The ghost alternates between its normal frightened sprite
        and its white blinking sprite.

        Args:
            delta_time: Time elapsed since the previous update, in seconds.
        """
        if not self.frightened:
            self.blink_timer = 0.0
            self.blink_white = False
            return

        remaining_ratio = self.frightened_timer / self.frightened_duration

        if remaining_ratio > 0.5:
            self.blink_interval = 0.5
        elif remaining_ratio > 0.25:
            self.blink_interval = 0.3
        elif remaining_ratio > 0.1:
            self.blink_interval = 0.15
        else:
            self.blink_interval = 0.07

        self.blink_timer += delta_time

        if self.blink_timer >= self.blink_interval:
            self.blink_timer -= self.blink_interval
            self.blink_white = not self.blink_white

    def set_eaten(self) -> None:
        """Set the ghost state after it has been eaten by the player.

        Disables the frightened state and chasing behavior, and resets
        the associated timers.
        """
        self.eaten = True
        self.frightened = False
        self.is_chasing = False

        self.frightened_timer = 0.0
        self.blink_timer = 0.0
        self.blink_white = False

    def update(
        self,
        target_x: int,
        target_y: int,
        delta_time: float,
    ) -> None:
        """Update the ghost's state, movement and animation.

        The ghost's behavior depends on its current state:
        - An eaten ghost returns to its starting position.
        - A frightened ghost moves randomly until the timer expires.
        - A normal ghost follows its target position.

        The animation is updated according to the resulting movement
        and current ghost state.

        Args:
            target_x: Target column when the ghost is chasing.
            target_y: Target row when the ghost is chasing.
            delta_time: Time elapsed since the previous update, in seconds.
        """

        previous_x = self.x
        previous_y = self.y

        if self.collision_grace_timer > 0:
            self.collision_grace_timer -= delta_time

        # Determine target and speed depending on ghost state
        if self.eaten:
            target_x = self.start_col
            target_y = self.start_row
            speed = 6.0

        elif self.frightened:
            target_x = random.choice(range(self.map_width))
            target_y = random.choice(range(self.map_height))
            speed = self.speed * 0.6

            self.frightened_timer -= delta_time
            self.update_frightened_blink(delta_time)

            if self.frightened_timer <= 0:
                self.frightened = False
                self.is_chasing = True
                self.frightened_timer = 0.0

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
                self.is_chasing = True
                self.frightened = False
                self.collision_grace_timer = 2.0

        is_moving = (
            self.x != previous_x
            or self.y != previous_y
        )

        animation_name = self.get_animation_name()

        self.animator.update(
            animation_name=animation_name,
            moving=is_moving,
            delta_time=delta_time,
        )

    def get_animation_name(self) -> str:
        """Determine the animation name corresponding to the ghost's state.

        Returns:
            "DEAD" if the ghost has been eaten, "FRIGHTENED" or
            "FRIGHTENED_WHITE" if it is frightened, or its current facing
            direction otherwise.
        """
        if self.eaten:
            return "DEAD"
        elif self.frightened:
            if self.blink_white:
                return "FRIGHTENED_WHITE"
            return "FRIGHTENED"

        return self.facing_direction

    def draw(
        self,
        screen: pygame.Surface,
        layout: ScreenLayout,
    ) -> None:
        """Draw the ghost using its current animation frame.

        The sprite is positioned according to the ghost's maze coordinates
        and scaled to fit the current maze cell. Scaled sprites are cached
        to avoid repeating the scaling operation.

        Args:
            screen: Pygame surface on which the ghost is drawn.
            layout: Screen layout providing maze dimensions, cell size
                and screen offsets.
        """

        center_x = int(layout.offset_x + self.x * layout.cell_size)
        center_y = int(layout.offset_y + self.y * layout.cell_size)

        # Get the current animation frame
        animation_name = self.animator.current_animation or "RIGHT"
        frame_index = self.animator.current_frame

        # Calculate sprite size
        sprite_size = int(layout.cell_size * 0.9)

        # Use cached scaled sprite if available
        cache_key: tuple[str, int, int] = (
            animation_name,
            frame_index,
            sprite_size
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


class RedGhost(Ghost):
    """
    Represent the red ghost with its
    specific starting position and speed.
    """
    def __init__(
        self,
        maze: list[list[int]],
        sprites: dict[str, list[pygame.Surface]],
        speed: float
    ) -> None:
        """Initialize the red ghost with its specific attributes.

        Args:
            maze: Two-dimensional maze representation.
            sprites: Animation frames available for the ghost.
            speed: Base movement speed before applying the
                ghost-specific factor.
        """
        super().__init__(
            maze,
            col=len(maze[1]) - 2,
            row=len(maze) - 1,
            color=(255, 0, 0),
            speed=speed * 0.7576,
            sprites=sprites,
        )


class BlueGhost(Ghost):
    """
    Represent the blue ghost with its
    specific starting position and speed.
    """
    def __init__(
        self,
        maze: list[list[int]],
        sprites: dict[str, list[pygame.Surface]],
        speed: float
    ) -> None:
        """Initialize the blue ghost with its specific attributes.

        Args:
            maze: Two-dimensional maze representation.
            sprites: Animation frames available for the ghost.
            speed: Base movement speed before applying the
                ghost-specific factor.
        """
        super().__init__(
            maze,
            col=1,
            row=0,
            color=(0, 0, 255),
            speed=speed * 0.9091,
            sprites=sprites,
        )


class PinkGhost(Ghost):
    """
    Represent the pink ghost with its
    specific starting position and speed.
    """
    def __init__(
        self,
        maze: list[list[int]],
        sprites: dict[str, list[pygame.Surface]],
        speed: float
    ) -> None:
        """Initialize the pink ghost with its specific attributes.

        Args:
            maze: Two-dimensional maze representation.
            sprites: Animation frames available for the ghost.
            speed: Base movement speed before applying the
                ghost-specific factor.
        """
        super().__init__(
            maze,
            col=0,
            row=len(maze) - 2,
            color=(255, 192, 203),
            speed=speed * 0.8182,
            sprites=sprites,
        )


class OrangeGhost(Ghost):
    """
    Represent the orange ghost with its
    specific starting position and speed.
    """
    def __init__(
        self,
        maze: list[list[int]],
        sprites: dict[str, list[pygame.Surface]],
        speed: float
    ) -> None:
        """Initialize the oramge ghost with its specific attributes.

        Args:
            maze: Two-dimensional maze representation.
            sprites: Animation frames available for the ghost.
            speed: Base movement speed before applying the
                ghost-specific factor.
        """
        super().__init__(
            maze,
            col=len(maze[0]) - 1,
            row=1,
            color=(255, 165, 0),
            speed=speed * 1.0,
            sprites=sprites,
        )
