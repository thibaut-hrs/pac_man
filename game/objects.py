import random
import pygame

from visualization.primitives import scale_image
from game.animation import SpriteAnimator


class ObjectsManager:
    """Manage the spawning, animation and collection of level objects.

    Objects appear at random eligible positions in the maze. Their
    animation and spawn timer are updated independently of the player.
    """
    def __init__(
        self,
        maze: list[list[int]],
        player_start: tuple[int, int],
        pacgums: set[tuple[int, int]],
        super_pacgums: set[tuple[int, int]],
        assets: list[pygame.Surface],
        ratio: float = 0.1,
        enabled: bool = False,
        other_collectibles: set[tuple[int, int]] | None = None,
    ) -> None:
        """Initialize a collectible object manager.

        Stores the maze and collectible positions, initializes the animation
        and calculates the delay before the first object spawn.

        Args:
            maze: Two-dimensional maze representation.
            player_start: Initial player position as a (row, column) tuple.
            pacgums: Positions occupied by normal pacgums.
            super_pacgums: Positions occupied by super pacgums.
            assets: Animation frames used by the collectible.
            ratio: Spawn frequency factor. Higher values produce shorter
                delays between spawns.
            enabled: Whether object spawning and animation are enabled.
            other_collectibles: Positions occupied by other collectible types.
        """
        self.maze = maze
        self.player_start = player_start
        self.pacgums = pacgums
        self.super_pacgums = super_pacgums
        self.other_collectibles = (
            other_collectibles if other_collectibles is not None else set()
        )

        self.ratio = ratio
        self.enabled = enabled

        self.objects: set[tuple[int, int]] = set()
        self.scaled_images: dict[tuple[int, int], pygame.Surface] = {}

        self.spawn_timer = self.get_next_spawn_delay()

        self.animator = SpriteAnimator(
            animations={"idle": assets},
            frame_duration=0.5,
            animation_type="simple",
        )

        self.animator.update(
            animation_name="idle",
            moving=True,
            delta_time=0.0,
        )

    def get_next_spawn_delay(self) -> float:
        """Calculate a random delay before the next object spawn.

        Returns:
            Random spawn delay in seconds. Returns infinity if spawning
            is disabled or the spawn ratio is not positive.
        """

        if not self.enabled or self.ratio <= 0:
            return float("inf")

        min_delay = 15.0
        max_delay = 45.0

        return random.uniform(min_delay, max_delay) / self.ratio

    def spawn(self, player_position: tuple[int, int]) -> None:
        """Spawn an object at a random eligible maze position.

        The selected position must be accessible and must not be occupied
        by the player, the starting position, pacgums or another object.

        Args:
            player_position: Current player position as a (row, column) tuple.
        """

        available_positions = []

        for row in range(len(self.maze)):
            for col in range(len(self.maze[0])):
                position = (row, col)

                if self.maze[row][col] == 15:
                    continue

                if position == self.player_start:
                    continue

                if position == player_position:
                    continue

                if position in self.pacgums or position in self.super_pacgums:
                    continue

                if position in self.objects:
                    continue

                if position in self.other_collectibles:
                    continue

                available_positions.append(position)

        if not available_positions:
            return

        position = random.choice(available_positions)
        self.objects.add(position)

    def update(
        self,
        delta_time: float,
        player_position: tuple[int, int],
    ) -> None:
        """Update the object animation and spawn timer.

        When the timer reaches zero, attempts to spawn a new object and
        calculates the delay before the following spawn.

        Args:
            delta_time: Time elapsed since the previous update, in seconds.
            player_position: Current player position as a (row, column) tuple.
        """

        if not self.enabled:
            return

        self.animator.update(
            animation_name="idle",
            moving=True,
            delta_time=delta_time,
        )

        self.spawn_timer -= delta_time

        if self.spawn_timer <= 0:
            self.spawn(player_position)
            self.spawn_timer = self.get_next_spawn_delay()

    def collect(self, player_position: tuple[int, int]) -> bool:
        """Remove an object if the player occupies its position.

        Args:
            player_position: Player position as a (row, column) tuple.

        Returns:
            True if an object was collected, False otherwise.
        """

        if player_position not in self.objects:
            return False

        self.objects.remove(player_position)
        return True

    def draw(
        self,
        screen: pygame.Surface,
        cell_size: float,
        offset_x: float,
        offset_y: float,
    ) -> None:
        """Draw all active objects using their current animation frame.

        The sprite is scaled to fit the maze cells. Scaled images are cached
        to avoid repeating the scaling operation.

        Args:
            screen: Pygame surface on which the objects are drawn.
            cell_size: Size of one maze cell in pixels.
            offset_x: Horizontal offset of the maze on the screen.
            offset_y: Vertical offset of the maze on the screen.
        """

        if not self.objects:
            return

        sprite_size = max(1, int(cell_size * 0.65))
        frame_index = self.animator.current_frame
        cache_key = (frame_index, sprite_size)

        if cache_key not in self.scaled_images:
            current_sprite = self.animator.get_current_frame()

            self.scaled_images[cache_key] = scale_image(
                current_sprite,
                sprite_size,
                sprite_size,
            )

        image = self.scaled_images[cache_key]

        for row, col in self.objects:
            center_x = int(offset_x + (col + 0.5) * cell_size)
            center_y = int(offset_y + (row + 0.5) * cell_size)

            image_rect = image.get_rect(center=(center_x, center_y))
            screen.blit(image, image_rect)


class AppleManager(ObjectsManager):
    """Manage apple spawning, animation and collection."""
    pass


class BlueberryManager(ObjectsManager):
    """Manage blueberry spawning, animation and collection."""
    pass


class CherryManager(ObjectsManager):
    """Manage cherry spawning, animation and collection."""
    pass


class GrapeManager(ObjectsManager):
    """Manage grape spawning, animation and collection."""
    pass


class WatermelonManager(ObjectsManager):
    """Manage watermelon spawning, animation and collection."""
    pass


class BananaManager(ObjectsManager):
    """Manage banana spawning, animation and collection."""
    pass
