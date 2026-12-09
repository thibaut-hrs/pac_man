# from visualization.visual_data import ScreenLayout, Images, CheatMode
# import pygame
# from visualization.primitives import scale_image
# from visualization.bitmap_font import draw_text
# from visualization.draw import draw_title


# def menu_screen(
#     screen: pygame.Surface, layout: ScreenLayout, images: Images, index: int = 1
# ) -> None:
#     draw_title(screen, layout, images)

#     options = ["Start", "Scores", "Cheat mode", "Instructions"]
#     start_y = int(layout.screen_height / 2 - 60)
#     spacing = 60

#     selected_text_width = 0
#     selected_y = 0

#     for i, option in enumerate(options):
#         is_selected = i == index
#         color = (255, 255, 0) if is_selected else (255, 255, 255)
#         scale = 4 if is_selected else 3
#         text_width = len(option) * (5 + 1) * 2
#         text_x = int(layout.screen_width / 2 - text_width / 2)
#         text_y = int(start_y + (i * spacing))

#         draw_text(screen, option, text_x, text_y, color, scale)

#         if is_selected:
#             selected_text_width = text_width
#             selected_y = text_y

#     pacman_img = scale_image(images.mini_pacman_img, 35, 35)

#     screen.blit(
#         pacman_img,
#         (
#             int(layout.screen_width / 2 - (selected_text_width / 2) - 45),
#             int(selected_y - 5),
#         ),
#     )


# def scores_screen(
#     screen: pygame.Surface,
#     layout: ScreenLayout,
#     images: Images,
#     scores: list[tuple[str, int, int]],
# ) -> None:
#     draw_title(screen, layout, images)

#     title_text = "HIGH SCORES"
#     title_width = len(title_text) * (5 + 1) * 2
#     draw_text(
#         screen,
#         title_text,
#         int(layout.screen_width / 2 - title_width / 2),
#         int(layout.screen_height / 2 - 100),
#         (30, 170, 255),
#         scale=2,
#     )

#     center_x = layout.screen_width / 2
#     col_rank_x = int(center_x - 180)
#     col_name_x = int(center_x - 80)
#     col_score_x = int(center_x + 60)
#     col_level_x = int(center_x + 160)

#     headers_y = int(layout.screen_height / 2 - 20)
#     header_color = (200, 200, 200)

#     draw_text(screen, "Name", col_name_x, headers_y, header_color, scale=2)
#     draw_text(screen, "Score", col_score_x, headers_y, header_color, scale=2)
#     draw_text(screen, "Level", col_level_x, headers_y, header_color, scale=2)

#     start_y = headers_y + 40
#     for i, (player_name, score, level) in enumerate(scores[:10]):
#         row_y = int(start_y + (i * 40))

#         is_first = i == 0
#         text_color = (255, 255, 0) if is_first else (255, 255, 255)

#         rank_str = f"#{i + 1}"

#         draw_text(screen, rank_str, col_rank_x, row_y, text_color, scale=2)
#         draw_text(screen, str(player_name), col_name_x, row_y, text_color, scale=2)
#         draw_text(screen, str(score), col_score_x, row_y, text_color, scale=2)
#         draw_text(screen, str(level), col_level_x, row_y, text_color, scale=2)

#     draw_esc(screen, layout, images)


# def cheat_screen(
#     screen: pygame.Surface,
#     layout: ScreenLayout,
#     images: Images,
#     index: int,
#     cheat: CheatMode,
# ) -> None:
#     draw_title(screen, layout, images)

#     title_text = "Cheat Mode"
#     title_width = len(title_text) * (5 + 1) * 2
#     draw_text(
#         screen,
#         title_text,
#         int(layout.screen_width / 2 - title_width / 2),
#         int(layout.screen_height / 2 - 80),
#         (180, 50, 220),
#         scale=2,
#     )

#     options = [
#         "Invincibility",
#         "Level skip(s)",
#         "Ghost freeze",
#         "Extra lives",
#         "Increased speed",
#     ]
#     values = [
#         cheat.invincibility,
#         cheat.level_skip,
#         cheat.ghost_freeze,
#         cheat.extra_live,
#         cheat.increased_speed,
#     ]

#     start_y = int(layout.screen_height / 2)
#     spacing = 50

#     center_x = layout.screen_width / 2
#     col_name_x = int(center_x - 180)
#     col_val_x = int(center_x + 100)

#     selected_y = 0

#     for i, (option, val) in enumerate(zip(options, values)):
#         is_selected = i == index

#         color = (0, 170, 255) if is_selected else (255, 255, 255)
#         val_color = (230, 50, 50) if not val else (50, 230, 50)

#         row_y = int(start_y + (i * spacing))

#         draw_text(screen, option, col_name_x, row_y, color, scale=2)
#         draw_text(screen, str(val), col_val_x, row_y, val_color, scale=2)

#         if is_selected:
#             selected_y = row_y

#     pacman_img = scale_image(images.mini_pacman_img, (24, 24))
#     screen.blit(
#         pacman_img,
#         (
#             int(col_name_x - 35),
#             int(selected_y),
#         ),
#     )

#     draw_esc(screen, layout, images)


# def instruction_screen(
#     screen: pygame.Surface, layout: ScreenLayout, images: Images
# ) -> None:
#     draw_title(screen, layout, images)

#     title_text = "HOW TO PLAY"
#     title_width = len(title_text) * (5 + 1) * 2
#     draw_text(
#         screen,
#         title_text,
#         int(layout.screen_width / 2 - title_width / 2),
#         int(layout.screen_height / 2 - 80),
#         (255, 255, 0),
#         scale=2,
#     )

#     header_color = (0, 170, 255)
#     text_color = (255, 255, 255)

#     left_margin = int(layout.screen_width / 2 - layout.screen_width / 6)
#     current_y = int(layout.screen_height / 2 - 20)
#     line_spacing = 30

#     def draw_section(header: str, lines: list[str]):
#         nonlocal current_y

#         draw_text(screen, header, left_margin, current_y, header_color, scale=2)
#         current_y += line_spacing

#         for line in lines:
#             draw_text(screen, line, left_margin, current_y, text_color, scale=2)
#             current_y += line_spacing

#         current_y += 15

#     draw_section(
#         "OBJECTIVE:",
#         ["Eat every pacgum in the maze before time runs out to clear the level."],
#     )

#     draw_section(
#         "CONTROLS:",
#         [
#             "Arrow Keys (UP, DOWN, LEFT, RIGHT) - Move.",
#             "P - Pause the game and display the pause menu.",
#             "Enter/Return - Confirm.",
#             "Esc - Leave the current menu.",
#         ],
#     )

#     draw_section(
#         "GAME PLAY:",
#         [
#             "Clear every pacgum and super pacgum in a level to move on to the next.",
#             "Super pacgums turn the ghosts frightened - eat them for bonus points!",
#             "Contact with a ghost that isn't frightened costs a life.",
#             "Failing to complete a level in the time limit costs a life.",
#         ],
#     )

#     draw_esc(screen, layout, images)


# def draw_esc(screen: pygame.Surface, layout: ScreenLayout, images: Images) -> None:
#     text = "Press ESC to return to the menu"
#     text_width = len(text) * (5 + 1) * 2
#     draw_text(
#         screen,
#         text,
#         int(layout.screen_width / 2 - text_width / 2),
#         int(layout.screen_height - 120),
#         (255, 255, 255),
#         scale=2,
#     )


# def draw_lose(screen: pygame.Surface, layout: ScreenLayout, images: Images) -> None:
#     draw_title(screen, layout, images)
#     text = "YOU LOST"
#     text_width = len(text) * (5 + 1) * 2
#     draw_text(
#         screen,
#         text,
#         int(layout.screen_width / 2 - text_width / 2),
#         int(layout.screen_height / 2 - 40),
#         (255, 0, 0),
#         scale=2,
#     )
#     draw_esc(screen, layout, images)
#     # To finish


from utils.check_wall import _has_W_wall, _has_S_wall, _has_N_wall, _has_E_wall
from game.ghosts import RedGhost, OrangeGhost, PinkGhost, BlueGhost
from visualization.visual_data import ScreenLayout, BaseLayout, Images, CheatMode
from game.player import Player
import pygame
from visualization.primitives import draw_rectangle, scale_image
from visualization.bitmap_font import draw_text
from visualization.draw import draw_title


def menu_screen(
    screen: pygame.Surface, layout: BaseLayout, images: Images, index: int = 1
) -> None:
    draw_title(screen, layout, images)

    options = ["start", "score", "cheat", "instructions"]

    start_y = layout.screen_height / 2 - 120
    spacing = 120

    button_width = int(layout.screen_width / 5)
    button_height = int(button_width * (230 / 778))

    for i, option in enumerate(options):
        is_selected = i == index

        state_suffix = "active" if is_selected else "inactive"
        raw_surf = getattr(images, f"{option}_{state_suffix}")

        surf = scale_image(raw_surf, button_width, button_height)

        image_x = layout.screen_width / 2 - surf.get_width() / 2
        image_y = start_y + (i * spacing)

        screen.blit(surf, (image_x, image_y))


def scores_screen(
    screen: pygame.Surface,
    layout: BaseLayout,
    images: Images,
    scores: list[tuple[str, int, int]],
) -> None:
    draw_title(screen, layout, images)

    title_width = int(layout.screen_width / 5)
    title_height = int(title_width * (230 / 778))
    raw_surf = images.score_active

    title_surf = scale_image(raw_surf, title_width, title_height)
    screen.blit(
        title_surf,
        (layout.screen_width / 2 - title_width / 2, layout.screen_height / 2 - 120),
    )

    center_x = int(layout.screen_width / 2)
    col_rank_x = center_x - 180
    col_name_x = center_x - 80
    col_score_x = center_x + 60
    col_level_x = center_x + 180

    headers_y = int(layout.screen_height / 2) + 40

    header_color = (200, 200, 200)

    draw_text(screen, "Name", col_name_x, headers_y, header_color, 3)
    draw_text(screen, "Score", col_score_x, headers_y, header_color, 3)
    draw_text(screen, "Level", col_level_x, headers_y, header_color, 3)

    start_y = headers_y + 60
    for i, (player_name, score, level) in enumerate(scores[:10]):
        row_y = start_y + (i * 50)

        is_first = i == 0
        text_color = (255, 255, 0) if is_first else (255, 255, 255)

        rank_str = f"#{i + 1}"

        draw_text(screen, rank_str, col_rank_x, row_y, text_color, 3)
        draw_text(screen, str(player_name), col_name_x, row_y, text_color, 3)
        draw_text(screen, str(score), col_score_x, row_y, text_color, 3)
        draw_text(screen, str(level), col_level_x, row_y, text_color, 3)

    draw_esc(screen, layout, images)


def cheat_screen(
    screen: pygame.Surface,
    layout: BaseLayout,
    images: Images,
    index: int,
    cheat: CheatMode,
    pause_style: bool = False,
) -> None:
    if pause_style:
        draw_title(screen, layout, images)
        box_y = draw_rectangle(
            screen,
            layout,
            box_height=350,
            y_decentering=-40,
        )
    else:
        draw_title(screen, layout, images)

        title_width = int(layout.screen_width / 5)
        title_height = int(title_width * (230 / 778))
        raw_surf = images.cheat_active

        title_surf = scale_image(raw_surf, title_width, title_height)
        screen.blit(
            title_surf,
            (
                layout.screen_width / 2 - title_width / 2,
                layout.screen_height / 2 - 120,
            ),
        )

    options = [
        "Invincibility",
        "Level skip(s)",
        "Ghost freeze",
        "Extra lives",
        "Increased speed",
    ]
    values = [
        cheat.invincibility,
        cheat.level_skip,
        cheat.ghost_freeze,
        cheat.extra_live,
        cheat.increased_speed,
    ]

    if pause_style:
        start_y = box_y + 45
        spacing = 60
    else:
        start_y = int(layout.screen_height / 2 + 30)
        spacing = 70

    center_x = int(layout.screen_width / 2)
    col_name_x = center_x - 180
    col_val_x = center_x + 150

    selected_y = 0

    for i, (option, val) in enumerate(zip(options, values)):
        is_selected = i == index

        color = (0, 170, 255) if is_selected else (255, 255, 255)
        val_color = (230, 50, 50) if not val else (50, 230, 50)

        row_y = start_y + (i * spacing)

        draw_text(screen, option, col_name_x, row_y, color, 3)
        draw_text(screen, str(val), col_val_x, row_y, val_color, 3)

        if is_selected:
            selected_y = row_y

    pacman_img = scale_image(images.mini_pacman_img, 24, 24)
    screen.blit(
        pacman_img,
        (
            col_name_x - 35,
            selected_y,
        ),
    )

    if not pause_style:
        draw_esc(screen, layout, images)


def instruction_screen(
    screen: pygame.Surface, layout: BaseLayout, images: Images
) -> None:
    draw_title(screen, layout, images)

    title_width = int(layout.screen_width / 5)
    title_height = int(title_width * (230 / 778))
    raw_surf = images.instructions_active

    title_surf = scale_image(raw_surf, title_width, title_height)
    screen.blit(
        title_surf,
        (layout.screen_width / 2 - title_width / 2, layout.screen_height / 2 - 120),
    )

    header_color = (0, 170, 255)
    text_color = (255, 255, 255)

    left_margin = int(layout.screen_width / 2 - layout.screen_width / 6)
    current_y = int(layout.screen_height / 2) + 30
    line_spacing = 30

    def draw_section(header: str, lines: list[str]):
        nonlocal current_y

        draw_text(screen, header, left_margin, current_y, header_color, 3)
        current_y += line_spacing

        for line in lines:
            draw_text(screen, line, left_margin, current_y, text_color, 2)
            current_y += line_spacing

        current_y += 15

    draw_section(
        "OBJECTIVE:",
        ["Eat every pacgum in the maze before time runs out to clear the level."],
    )

    draw_section(
        "CONTROLS:",
        [
            "Arrow Keys (UP, DOWN, LEFT, RIGHT) - Move.",
            "P - Pause the game and display the pause menu.",
            "Enter/Return - Confirm.",
            "Esc - Leave the current menu.",
        ],
    )

    draw_section(
        "GAME PLAY:",
        [
            "Clear every pacgum and super pacgum in a level to move on to the next.",
            "Super pacgums turn the ghosts frightened - eat them for bonus points!",
            "Contact with a ghost that isn't frightened costs a life.",
            "Failing to complete a level in the time limit costs a life.",
        ],
    )

    draw_esc(screen, layout, images)


def draw_esc(screen: pygame.Surface, layout: ScreenLayout, images: Images) -> None:
    text = "Press ESC to return to the menu"
    scale = 2
    estimated_width = len(text) * 7 * scale

    draw_text(
        screen,
        text,
        int(layout.screen_width / 2 - estimated_width / 2),
        int(layout.screen_height - 120),
        (255, 255, 255),
        scale
    )
