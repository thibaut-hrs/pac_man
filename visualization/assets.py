import pygame
from pathlib import Path


class GameAssets:
    """Load and store the graphical assets used throughout the game.

    All sprites are loaded during initialization and exposed through
    attributes organized by entity and animation type.
    """

    def __init__(self) -> None:
        """Initialize the game assets by loading all required sprites."""
        self.player_sprites = self.load_player_sprites()
        self.ghost_sprites = self.load_ghost_sprites()
        self.cherry_sprites = self.load_cherry_sprites()
        self.apple_sprites = self.load_apple_sprites()
        self.watermelon_sprites = self.load_watermelon_sprites()
        self.blueberry_sprites = self.load_blueberry_sprites()
        self.grape_sprites = self.load_grape_sprites()
        self.bat_sprites = self.load_bat_sprites()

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

        # Load the shared frightened animation once
        frightened_folder = Path("assets/ghosts/frightened")
        dead_folder = Path("assets/ghosts/dead")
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

            folder = Path("assets/ghosts") / ghost_name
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

    def load_cherry_sprites(self) -> list[pygame.Surface]:
        """Load the animation sprites for the cherry collectible.

        Returns:
            A list containing the loaded animation frames.

        Raises:
            RuntimeError: If a required sprite cannot be loaded.
        """
        sprites: list[pygame.Surface] = []
        folder = Path("assets/game/cherry")

        for filename in ["cherry_1.png", "cherry_2.png"]:
            image_path = folder / filename

            try:
                image = pygame.image.load(image_path).convert_alpha()
                sprites.append(image)

            except (pygame.error, FileNotFoundError) as e:
                raise RuntimeError(
                    f"Unable to load sprite: {image_path}"
                ) from e

        return sprites

    def load_apple_sprites(self) -> list[pygame.Surface]:
        """Load the animation sprites for the apple collectible.

        Returns:
            A list containing the loaded animation frames.

        Raises:
            RuntimeError: If a required sprite cannot be loaded.
        """
        sprites: list[pygame.Surface] = []
        folder = Path("assets/game/apple")

        for filename in ["apple_1.png", "apple_2.png"]:
            image_path = folder / filename

            try:
                image = pygame.image.load(image_path).convert_alpha()
                sprites.append(image)

            except (pygame.error, FileNotFoundError) as e:
                raise RuntimeError(
                    f"Unable to load sprite: {image_path}"
                ) from e

        return sprites

    def load_watermelon_sprites(self) -> list[pygame.Surface]:
        """Load the animation sprites for the watermelon collectible.

        Returns:
            A list containing the loaded animation frames.

        Raises:
            RuntimeError: If a required sprite cannot be loaded.
        """
        sprites: list[pygame.Surface] = []
        folder = Path("assets/game/watermelon")

        for filename in ["watermelon_1.png", "watermelon_2.png"]:
            image_path = folder / filename

            try:
                image = pygame.image.load(image_path).convert_alpha()
                sprites.append(image)

            except (pygame.error, FileNotFoundError) as e:
                raise RuntimeError(
                    f"Unable to load sprite: {image_path}"
                ) from e

        return sprites

    def load_blueberry_sprites(self) -> list[pygame.Surface]:
        """Load the animation sprites for the blueberry collectible.

        Returns:
            A list containing the loaded animation frames.

        Raises:
            RuntimeError: If a required sprite cannot be loaded.
        """
        sprites: list[pygame.Surface] = []
        folder = Path("assets/game/blueberry")

        for filename in ["blueberry_1.png", "blueberry_2.png"]:
            image_path = folder / filename

            try:
                image = pygame.image.load(image_path).convert_alpha()
                sprites.append(image)

            except (pygame.error, FileNotFoundError) as e:
                raise RuntimeError(
                    f"Unable to load sprite: {image_path}"
                ) from e

        return sprites

    def load_grape_sprites(self) -> list[pygame.Surface]:
        """Load the animation sprites for the grape collectible.

        Returns:
            A list containing the loaded animation frames.

        Raises:
            RuntimeError: If a required sprite cannot be loaded.
        """
        sprites: list[pygame.Surface] = []
        folder = Path("assets/game/grape")

        for filename in ["grape_1.png", "grape_2.png"]:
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
