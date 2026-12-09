from dataclasses import dataclass
from get_data.parsing_scores import get_scores
import pygame
from typing import Protocol


@dataclass
class Images:
    bg_image = pygame.image.load("assets/background.jpg")
    title_img = pygame.image.load("assets/title.png")
    mini_pacman_img = pygame.image.load("assets/pacman.png")
    empty_heart = pygame.image.load("assets/game/heart/empty_heart.png")
    heart = pygame.image.load("assets/game/heart/heart.png")
    half_heart = pygame.image.load("assets/game/heart/half_heart.png")

    start_active = pygame.image.load("assets/start_screen/start_active.png")
    start_inactive = pygame.image.load(
        "assets/start_screen/start_inactive.png"
    )
    score_active = pygame.image.load("assets/start_screen/score_active.png")
    score_inactive = pygame.image.load(
        "assets/start_screen/score_inactive.png"
    )
    cheat_active = pygame.image.load("assets/start_screen/cheat_active.png")
    cheat_inactive = pygame.image.load(
        "assets/start_screen/cheat_inactive.png"
    )
    instructions_active = pygame.image.load(
        "assets/start_screen/instructions_active.png"
    )
    instructions_inactive = pygame.image.load(
        "assets/start_screen/instructions_inactive.png"
    )


class BaseLayout(Protocol):
    screen_width: int
    screen_height: int


@dataclass
class ScreenLayout():
    def __init__(
        self,
        maze: list[list[int]],
        screen_width: int = 2100,
        screen_height: int = 1350,
        padding: int = 150
    ) -> None:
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
    def __init__(
        self,
        screen_width: int = 2100,
        screen_height: int = 1500,
        padding: int = 150
    ):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.padding = padding

        self.center_x = self.screen_width // 2
        self.center_y = self.screen_height // 2

        self.available_width = self.screen_width - 2 * self.padding
        self.available_height = self.screen_height - 2 * self.padding


@dataclass
class CheatMode:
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
    main_index = 0
    cheat_index = 0
    pause_index = 0
