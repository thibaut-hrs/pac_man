from get_data.parsing_scores import get_scores
from utils.resource_path import get_base_path
from dataclasses import dataclass
from typing import Protocol
import pygame


@dataclass
class Images:
    """Store the graphical images used by menus and game interfaces.

    The images are loaded from the assets directory when the class
    is defined and are accessible through class attributes.
    """
    _assets_dir = get_base_path() / "assets"

    bg_image = pygame.image.load(str(_assets_dir / "background.jpg"))
    title_img = pygame.image.load(str(_assets_dir / "title.png"))
    mini_pacman_img = pygame.image.load(str(_assets_dir / "pacman.png"))
    empty_heart = pygame.image.load(
        str(_assets_dir / "game" / "heart" / "empty_heart.png")
    )
    heart = pygame.image.load(
        str(_assets_dir / "game" / "heart" / "heart.png")
    )
    half_heart = pygame.image.load(
        str(_assets_dir / "game" / "heart" / "half_heart.png")
    )

    start_active = pygame.image.load(
        str(_assets_dir / "start_screen" / "start_active.png")
    )
    start_inactive = pygame.image.load(
        str(_assets_dir / "start_screen" / "start_inactive.png")
    )
    score_active = pygame.image.load(
        str(_assets_dir / "start_screen" / "score_active.png")
    )
    score_inactive = pygame.image.load(
        str(_assets_dir / "start_screen" / "score_inactive.png")
    )
    cheat_active = pygame.image.load(
        str(_assets_dir / "start_screen" / "cheat_active.png")
    )
    cheat_inactive = pygame.image.load(
        str(_assets_dir / "start_screen" / "cheat_inactive.png")
    )
    instructions_active = pygame.image.load(
        str(_assets_dir / "start_screen" / "instructions_active.png")
    )
    instructions_inactive = pygame.image.load(
        str(_assets_dir / "start_screen" / "instructions_inactive.png")
    )


class BaseLayout(Protocol):
    """Define the common interface for screen layouts."""
    screen_width: int
    screen_height: int


@dataclass
class ScreenLayout():
    """Calculate the dimensions and positioning of the game maze.

    Determines the size of each maze cell, the wall thickness,
    and the offsets required to center the maze on the screen.

    Attributes:
        screen_width: Width of the game window.
        screen_height: Height of the game window.
        padding: Minimum spacing reserved around the maze.
        row_len: Number of rows in the maze.
        col_len: Number of columns in the maze.
        cell_size: Size of a single maze cell in pixels.
        line_size: Thickness of the maze walls.
        offset_x: Horizontal offset used to center the maze.
        offset_y: Vertical offset used to center the maze.
    """
    def __init__(
        self,
        maze: list[list[int]],
        screen_width: int = 2100,
        screen_height: int = 1350,
        padding: int = 150
    ) -> None:
        """Initialize the maze layout and calculate its display dimensions.

        Args:
            maze: Two-dimensional maze representation.
            screen_width: Width of the game window in pixels.
            screen_height: Height of the game window in pixels.
            padding: Minimum margin reserved around the maze.
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.padding = padding

        self.row_len = len(maze)
        self.col_len = len(maze[0])

        available_width = self.screen_width - (self.padding * 2)
        available_height = self.screen_height - (self.padding * 2)

        self.cell_size = min(
            available_width / self.col_len,
            available_height / self.row_len
        )

        self.line_size = (
            4 if self.row_len < 10
            else (3 if self.row_len < 20 else 2)
        )

        self.offset_x = (self.screen_width - self.cell_size * self.col_len) / 2
        self.offset_y = (
            self.screen_height - self.cell_size * self.row_len
        ) / 2


@dataclass
class MenuLayout:
    """Calculate the dimensions and reference coordinates of menu screens.

    Provides screen center coordinates and the available display area
    after applying the configured padding.

    Attributes:
        screen_width: Width of the game window.
        screen_height: Height of the game window.
        padding: Margin reserved around menu content.
        center_x: Horizontal center of the screen.
        center_y: Vertical center of the screen.
        available_width: Width available for menu content.
        available_height: Height available for menu content.
    """
    def __init__(
        self,
        screen_width: int = 2100,
        screen_height: int = 1500,
        padding: int = 150
    ):
        """Initialize the menu layout and calculate its reference dimensions.

        Args:
            screen_width: Width of the game window in pixels.
            screen_height: Height of the game window in pixels.
            padding: Margin reserved around menu content.
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.padding = padding

        self.center_x = self.screen_width // 2
        self.center_y = self.screen_height // 2

        self.available_width = self.screen_width - 2 * self.padding
        self.available_height = self.screen_height - 2 * self.padding


@dataclass
class CheatMode:
    """Store the activation states of the available gameplay cheats.

    Attributes:
        invincibility: Whether the player is protected from ghost collisions.
        level_skip: Whether the player can skip the current level.
        ghost_freeze: Whether ghost movement is disabled.
        extra_live: Whether the extra-lives cheat is enabled.
        extra_lives_applied: Whether the extra lives have already been granted.
        increased_speed: Whether the player speed bonus is enabled.
        cheat_attrs: Names of the cheat attributes that can be toggled.
    """
    invincibility: bool = False
    level_skip: bool = False
    ghost_freeze: bool = False
    extra_live: bool = False
    extra_lives_applied: bool = False
    increased_speed: bool = False
    cheat_attrs = [
        "invincibility", "level_skip", "ghost_freeze",
        "extra_live", "increased_speed"
    ]


@dataclass
class States:
    """Store the available game states and the current application state.

    Also maintains the player's name, the highscore table,
    and the application running flag.

    Attributes:
        menu: Main menu state identifier.
        score: Highscore screen state identifier.
        cheat: Cheat menu state identifier.
        instruction: Instructions screen state identifier.
        game: Gameplay state identifier.
        lose: Game-over state identifier.
        win: Victory state identifier.
        pause: Pause menu state identifier.
        pause_cheat: Cheat menu opened from the pause screen.
        next_level: Level transition state identifier.
        new_collectible: Newly unlocked collectible introduction state.
        main_screens: List of main menu screen identifiers.
        current_state: Identifier of the currently active game state.
        running: Whether the main application loop should continue.
        scores: Stored highscore entries.
        player_name: Name currently entered by the player.
        level_skip: Whether a level skip has been requested.
    """
    menu: str = "menu"
    score: str = "score"
    cheat: str = "cheat"
    instruction: str = "instruction"
    game: str = "game"
    lose: str = "lose"
    win: str = "win"
    pause: str = "pause"
    pause_cheat: str = "pause_cheat"
    next_level: str = "next_level"
    new_collectible: str = "new_collectible"
    main_screens = ["start", score, cheat, instruction]

    current_state: str = "menu"
    running: bool = True

    scores = get_scores()
    player_name = ""
    level_skip = False


@dataclass
class Indexes:
    """Store the selected option indexes for the different menus.

    Attributes:
        main_index: Currently selected main menu option.
        cheat_index: Currently selected cheat option.
        pause_index: Currently selected pause menu option.
    """
    main_index = 0
    cheat_index = 0
    pause_index = 0
