import pygame
from pathlib import Path


class GameAssets:

    def __init__(self) -> None:
        self.player_sprites = self.load_player_sprites()

    def load_player_sprites(
        self
    ) -> dict[str, list[pygame.Surface]]:

        directions = ["UP", "DOWN", "LEFT", "RIGHT"]

        player_sprites = {}

        for direction in directions:
            folder = Path("assets/pacman") / direction.lower()

            sprites = []

            for filename in ["closed.png", "half_open.png", "open.png"]:
                image_path = folder / filename

                try:
                    image = pygame.image.load(image_path).convert_alpha()
                    sprites.append(image)

                except (pygame.error, FileNotFoundError) as e:
                    raise RuntimeError(
                        f"Unable to load sprite: {image_path}"
                    ) from e

            player_sprites[direction] = sprites

        return player_sprites