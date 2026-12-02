import pygame
from dataclasses import dataclass


class Design:
    def __init__(self) -> None:
        self.font_24 = pygame.font.SysFont("Arial", 24)
        self.font_35 = pygame.font.SysFont("Arial", 35)
        self.font_45 = pygame.font.SysFont("Arial", 45)
        self.font_50 = pygame.font.SysFont("Arial", 50)
        self.text_color = (255, 255, 255)

        self.bg_image = pygame.image.load("assets/background.jpg")
        self.title_img = pygame.image.load("assets/title.png")
        self.mini_pacman_img = pygame.image.load("assets/pacman.png")

        self.start_active = pygame.image.load("assets/start_screen/start_active.png")
        self.start_inactive = pygame.image.load("assets/start_screen/start_inactive.png")
        self.score_active = pygame.image.load("assets/start_screen/score_active.png")
        self.score_inactive = pygame.image.load("assets/start_screen/score_inactive.png")
        self.cheat_active = pygame.image.load("assets/start_screen/cheat_active.png")
        self.cheat_inactive = pygame.image.load("assets/start_screen/cheat_inactive.png")
        self.instructions_active = pygame.image.load("assets/start_screen/instructions_active.png")
        self.instructions_inactive = pygame.image.load("assets/start_screen/instructions_inactive.png")

class ScreenLayout:
    def __init__(
        self,
        maze: list[list[int]],
        screen_width: int = 2100,
        screen_height: int = 1500,
        padding: int = 150,
    ) -> None:
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.padding = padding

        self.row_len = len(maze)
        self.col_len = len(maze[0])

        available_width = self.screen_width - (self.padding * 2)
        available_height = self.screen_height - (self.padding * 2)

        self.cell_size = min(
            available_width / self.col_len, available_height / self.row_len
        )
        self.line_size = 4 if self.row_len < 10 else (3 if self.row_len < 20 else 2)

        self.offset_x = (self.screen_width - self.cell_size * self.col_len) / 2
        self.offset_y = (self.screen_height - self.cell_size * self.row_len) / 2

@dataclass
class CheatMode:
    invincibility: bool = False # Done
    level_skip: bool = False # To be done after
    ghost_freeze: bool = False # To be done
    extra_live: bool = False
    increased_speed: bool = False