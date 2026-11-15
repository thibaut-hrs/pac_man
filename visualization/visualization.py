import pygame
from pydantic import BaseModel
from get_data.parsing_config import BasicData
from utils.check_wall import _has_W_wall, _has_S_wall, _has_N_wall, _has_E_wall
from utils.get_player_start import get_player_start
from game.player import Player
from game.pacgums import PacgumManager
from game.score import ScoreManager


class Design:
    def __init__(self) -> None:
        self.font = pygame.font.SysFont("Arial", 24)
        self.text_color = (255, 255, 255)
        
        self.bg_image = pygame.image.load("assets/background.jpg")

class BasicDataScreen(BaseModel):
    screen_height: int = 1000
    screen_width: int = 1600
    padding: int = 150


def draw_score(
    screen: pygame.Surface,
    font: pygame.font.Font,
    score: int,
) -> None:
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (20, 20))


def main_visual(maze: list[list[int]], data: BasicData):
    row_len = len(maze)
    col_len = len(maze[0])
    pygame.init()
    screen_data = BasicDataScreen()
    design = Design()
    
    available_height = screen_data.screen_height - (screen_data.padding * 2)
    available_width = screen_data.screen_width - (screen_data.padding * 2)
    cell_size_from_height = available_height / row_len
    cell_size_from_width = available_width / col_len
    cell_size = min(cell_size_from_height, cell_size_from_width)
    line_size = (4 if row_len < 10 else
        (3 if row_len < 20 else 2))

    offset_x = (screen_data.screen_width - cell_size * col_len) / 2
    offset_y = (screen_data.screen_height - cell_size * row_len) / 2

    player_start = get_player_start(maze)
    player = Player(player_start)
    pacgums = PacgumManager(maze, player_start, ratio=0.7)
    score_manager = ScoreManager(
        data.points_per_pacgum,
        data.points_per_super_pacgum,
        data.points_per_ghost
    )

    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((screen_data.screen_width, screen_data.screen_height))
    pygame.display.set_caption("Pac-man")
    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            previous_position = (player.row, player.col)

            player.handle_input(event)

            current_position = (player.row, player.col)

        if current_position != previous_position:
            collected = pacgums.collect(current_position)

            if collected is not None:
                score_manager.collect_pacgum(collected)

        delta_time = clock.tick(60) / 1000
        player.update(maze, delta_time)

        bg_image = pygame.transform.scale(
                                        design.bg_image,
                                        (screen_data.screen_width,
                                        screen_data.screen_height)
                                        )
        screen.blit(bg_image, (0, 0))

        for row in range(row_len):
            for col in range(col_len):
                x = ((screen_data.screen_width - cell_size * col_len) / 2) + cell_size * col
                y = ((screen_data.screen_height - cell_size * row_len) / 2) + cell_size * row

                if _has_N_wall(maze[row][col]):
                    pygame.draw.line(screen, "green", (x, y), (x + cell_size, y), line_size)

                if _has_S_wall(maze[row][col]):
                    pygame.draw.line(screen, "green", (x, y + cell_size), (x + cell_size, y + cell_size), line_size)

                if _has_W_wall(maze[row][col]):
                    pygame.draw.line(screen, "green", (x, y), (x, y + cell_size), line_size)

                if _has_E_wall(maze[row][col]):
                    pygame.draw.line(screen, "green", (x + cell_size, y), (x + cell_size, y + cell_size), line_size)

        pacgums.draw(
            screen,
            cell_size,
            offset_x,
            offset_y,
        )

        player.draw(
            screen,
            cell_size,
            offset_x,
            offset_y,
        )

        draw_score(
            screen,
            design.font,
            score_manager.score,
        )

        pygame.display.flip()

    pygame.quit()