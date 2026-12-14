from utils.resource_path import get_base_path
from pathlib import Path
import pygame


class GameAssets:
    """Load and store the graphical assets used throughout the game.

    All sprites are loaded during initialization and exposed through
    attributes organized by entity and animation type.
    """

    def __init__(self) -> None:
        """Initialize the game assets by loading all required sprites."""
        self.assets_dir = get_base_path() / "assets"
        self.player_sprites = self.load_player_sprites()
        self.ghost_sprites = self.load_ghost_sprites()
        self.bat_sprites = self.load_bat_sprites()
        self.cherry_sprites = self.load_sprites("cherry")
        self.apple_sprites = self.load_sprites("apple")
        self.watermelon_sprites = self.load_sprites("watermelon")
        self.blueberry_sprites = self.load_sprites("blueberry")
        self.grape_sprites = self.load_sprites("grape")
        self.banana_sprites = self.load_sprites("banana")

    def load_player_sprites(
        self
    ) -> dict[str, list[pygame.Surface]]:
        """Load the animation sprites for the player in each direction.

        Returns:
            A dictionary mapping each movement direction to its list of
            animation frames.

        Raises:
            RuntimeError: If a required sprite cannot be loaded.
        """

        directions = ["UP", "DOWN", "LEFT", "RIGHT"]

        player_sprites = {}
        pacman_dir = self.assets_dir / "pacman"
        for direction in directions:
            folder = pacman_dir / direction.lower()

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

    def load_ghost_sprites(
        self,
    ) -> dict[str, dict[str, list[pygame.Surface]]]:
        """Load normal, frightened, and dead animations for every ghost.

        Normal directional animations are loaded separately for each ghost.
        Frightened and dead animations are shared between all ghosts.

        Returns:
            A dictionary mapping each ghost name to its available animations.

        Raises:
            RuntimeError: If a required sprite cannot be loaded.
        """

        ghost_names = [
            "RedGhost",
            "BlueGhost",
            "PinkGhost",
            "OrangeGhost",
        ]

        directions = ["UP", "DOWN", "LEFT", "RIGHT"]

        ghost_sprites = {}

        ghosts_dir = self.assets_dir / "ghosts"

        frightened_folder = ghosts_dir / "frightened"
        dead_folder = ghosts_dir / "dead"
        frightened_sprites = []
        dead_sprites = []

        for i in range(1, 5):
            image_path = frightened_folder / f"frightened_{i}.png"
            dead_image_path = dead_folder / f"dead_{i}.png"
            try:
                if i < 3:
                    image = pygame.image.load(dead_image_path).convert_alpha()
                    dead_sprites.append(image)
                image = pygame.image.load(image_path).convert_alpha()
                frightened_sprites.append(image)

            except (pygame.error, FileNotFoundError) as e:
                raise RuntimeError(
                    f"Unable to load sprite: {image_path}"
                ) from e

        # Load normal animations for each ghost
        for ghost_name in ghost_names:

            folder = ghosts_dir / ghost_name
            animations = {}

            for direction in directions:

                sprites = []

                for i in range(1, 3):
                    image_path = folder / f"{direction.lower()}_{i}.png"

                    try:
                        image = pygame.image.load(image_path).convert_alpha()
                        sprites.append(image)

                    except (pygame.error, FileNotFoundError) as e:
                        raise RuntimeError(
                            f"Unable to load sprite: {image_path}"
                        ) from e

                animations[direction] = sprites

            # Add the shared frightened animation
            animations["FRIGHTENED"] = frightened_sprites[:2]
            animations["FRIGHTENED_WHITE"] = frightened_sprites[2:]
            animations["DEAD"] = dead_sprites

            ghost_sprites[ghost_name] = animations

        return ghost_sprites

    def load_sprites(self, name: str) -> list[pygame.Surface]:
        """Load animation frames for a collectible item.

        Args:
            name: Name of the collectible subdirectory and sprite prefix.

        Returns:
            A list of loaded animation frame surfaces for the collectible.

        Raises:
            RuntimeError: If a required sprite file cannot be loaded.
        """
        sprites: list[pygame.Surface] = []
        folder = self.assets_dir / "game" / name

        for filename in [f"{name}_1.png", f"{name}_2.png"]:
            image_path = folder / filename

            try:
                image = pygame.image.load(image_path).convert_alpha()
                sprites.append(image)

            except (pygame.error, FileNotFoundError) as e:
                raise RuntimeError(
                    f"Unable to load sprite: {image_path}"
                ) from e

        return sprites

    def load_bat_sprites(self) -> dict[str, list[pygame.Surface]]:
        """Load the animation sprites for the bat in each direction.

        Returns:
            A dictionary mapping each movement direction to its list of
            animation frames.

        Raises:
            RuntimeError: If a required sprite cannot be loaded.
        """

        directions = ["UP", "DOWN", "LEFT", "RIGHT"]

        bat_sprites = {}

        for direction in directions:
            folder = Path("assets/bat") / direction.lower()

            sprites = []

            for i in range(1, 3):
                image_path = folder / f"{direction.lower()}_{i}.png"

                try:
                    image = pygame.image.load(image_path).convert_alpha()
                    sprites.append(image)

                except (pygame.error, FileNotFoundError) as e:
                    raise RuntimeError(
                        f"Unable to load sprite: {image_path}"
                    ) from e

            bat_sprites[direction] = sprites

        return bat_sprites
