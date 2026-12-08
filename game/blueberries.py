# import random
# import pygame

# from visualization.primitives import scale_image
# from game.animation import SpriteAnimator


# class BlueberryManager:
#     def __init__(
#         self,
#         maze: list[list[int]],
#         player_start: tuple[int, int],
#         pacgums: set[tuple[int, int]],
#         super_pacgums: set[tuple[int, int]],
#         assets: list[pygame.Surface],
#         ratio: float = 0.1,
#         enabled: bool = False,
#         other_collectibles: tuple[set[tuple[int, int]], ...] = (),
#     ) -> None:
#         self.maze = maze
#         self.player_start = player_start
#         self.pacgums = pacgums
#         self.super_pacgums = super_pacgums
#         self.other_collectibles = other_collectibles

#         self.ratio = ratio
#         self.enabled = enabled

#         self.blueberries: set[tuple[int, int]] = set()
#         self.scaled_images: dict[tuple[int, int], pygame.Surface] = {}

#         self.spawn_timer = self.get_next_spawn_delay()

#         self.animator = SpriteAnimator(
#             animations={"idle": assets},
#             frame_duration=0.5,
#             animation_type="simple",
#         )

#         self.animator.update(
#             animation_name="idle",
#             moving=True,
#             delta_time=0.0,
#         )

#     def get_next_spawn_delay(self) -> float:
#         """Return a random delay before the next blueberry appears."""

#         if not self.enabled or self.ratio <= 0:
#             return float("inf")

#         min_delay = 15.0
#         max_delay = 45.0

#         return random.uniform(min_delay, max_delay) / self.ratio

#     def spawn(self, player_position: tuple[int, int]) -> None:
#         """Spawn one blueberry on a random eligible cell."""

#         available_positions = []

#         for row in range(len(self.maze)):
#             for col in range(len(self.maze[0])):
#                 position = (row, col)

#                 if self.maze[row][col] == 15:
#                     continue

#                 if position == self.player_start or position == player_position:
#                     continue

#                 if position in self.pacgums or position in self.super_pacgums:
#                     continue

#                 if position in self.blueberries:
#                     continue

#                 if any(
#                     position in collectibles
#                     for collectibles in self.other_collectibles
#                 ):
#                     continue

#                 available_positions.append(position)

#         if not available_positions:
#             return

#         position = random.choice(available_positions)
#         self.blueberries.add(position)

#     def update(
#         self,
#         delta_time: float,
#         player_position: tuple[int, int],
#     ) -> None:
#         """Update the blueberry animation and spawn timer."""

#         if not self.enabled:
#             return

#         self.animator.update(
#             animation_name="idle",
#             moving=True,
#             delta_time=delta_time,
#         )

#         self.spawn_timer -= delta_time

#         if self.spawn_timer <= 0:
#             self.spawn(player_position)
#             self.spawn_timer = self.get_next_spawn_delay()

#     def collect(self, player_position: tuple[int, int]) -> bool:
#         """Remove a blueberry if the player collects it."""

#         if player_position not in self.blueberries:
#             return False

#         self.blueberries.remove(player_position)
#         return True

#     def draw(
#         self,
#         screen: pygame.Surface,
#         cell_size: int,
#         offset_x: int,
#         offset_y: int,
#     ) -> None:
#         """Draw all blueberries."""

#         if not self.enabled:
#             return

#         image = self.animator.get_current_frame()
#         size = int(cell_size * 0.5)

#         for row, col in self.blueberries:
#             if (size, size) not in self.scaled_images:
#                 self.scaled_images[(size, size)] = scale_image(
#                     image,
#                     size,
#                     size,
#                 )

#             scaled_image = self.scaled_images[(size, size)]

#             x = int(offset_x + col * cell_size + (cell_size - size) / 2)
#             y = int(offset_y + row * cell_size + (cell_size - size) / 2)

#             screen.blit(scaled_image, (x, y))
