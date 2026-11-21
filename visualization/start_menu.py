from visualization.visual_data import ScreenLayout, Design, CheatMode
import pygame

def draw_title(screen: pygame.Surface, layout: ScreenLayout, design: Design) -> None:
    title_img = pygame.transform.scale(
        design.title_img, (int(layout.screen_width / 3), int(layout.screen_height / 6))
    )
    screen.blit(
        title_img,
        (
            layout.screen_width / 2 - layout.screen_width / 6,
            layout.screen_height / 2 - 350,
        ),
    )


def draw_menu(
    screen: pygame.Surface, layout: ScreenLayout, design: Design, index: int = 1
) -> None:
    draw_title(screen, layout, design)

    options = ["Start", "Scores", "Cheat mode", "Instructions"]
    start_y = layout.screen_height / 2 - 60
    spacing = 60

    selected_text_width = 0
    selected_y = 0

    for i, option in enumerate(options):
        is_selected = i == index
        color = (255, 255, 0) if is_selected else (255, 255, 255)

        text_surf = design.font_35.render(option, True, color)
        text_x = layout.screen_width / 2 - text_surf.get_width() / 2
        text_y = start_y + (i * spacing)

        screen.blit(text_surf, (text_x, text_y))

        if is_selected:
            selected_text_width = text_surf.get_width()
            selected_y = text_y

    pacman_img = pygame.transform.scale(design.mini_pacman_img, (35, 35))

    screen.blit(
        pacman_img,
        (
            layout.screen_width / 2 - (selected_text_width / 2) - 45,
            selected_y - 5,
        ),
    )


def draw_scores(
    screen: pygame.Surface,
    layout: ScreenLayout,
    design: Design,
    scores: list[tuple[str, int, int]],
) -> None:
    draw_title(screen, layout, design)

    prompt_text = design.font_35.render("HIGH SCORES", True, (30, 170, 255))
    screen.blit(
        prompt_text,
        (
            layout.screen_width / 2 - prompt_text.get_width() / 2,
            layout.screen_height / 2 - 100,
        ),
    )

    center_x = layout.screen_width / 2
    col_rank_x = center_x - 180
    col_name_x = center_x - 80
    col_score_x = center_x + 60
    col_level_x = center_x + 160

    headers_y = layout.screen_height / 2 - 20

    header_color = (200, 200, 200)

    name_header = design.font_24.render("Name", True, header_color)
    score_header = design.font_24.render("Score", True, header_color)
    level_header = design.font_24.render("Level", True, header_color)

    screen.blit(name_header, (col_name_x, headers_y))
    screen.blit(score_header, (col_score_x, headers_y))
    screen.blit(level_header, (col_level_x, headers_y))

    start_y = headers_y + 40
    for i, (player_name, score, level) in enumerate(scores[:10]):
        row_y = start_y + (i * 40)

        is_first = i == 0
        text_color = (255, 255, 0) if is_first else (255, 255, 255)

        rank_str = f"#{i + 1}"

        rank_surf = design.font_24.render(rank_str, True, text_color)
        name_surf = design.font_24.render(str(player_name), True, text_color)
        score_surf = design.font_24.render(str(score), True, text_color)
        level_surf = design.font_24.render(str(level), True, text_color)

        screen.blit(rank_surf, (col_rank_x, row_y))
        screen.blit(name_surf, (col_name_x, row_y))
        screen.blit(score_surf, (col_score_x, row_y))
        screen.blit(level_surf, (col_level_x, row_y))

    draw_esc(screen, layout, design)


def draw_cheat(
    screen: pygame.Surface,
    layout: ScreenLayout,
    design: Design,
    index: int,
    cheat: CheatMode,
) -> None:
    draw_title(screen, layout, design)

    prompt_text = design.font_50.render("Cheat Mode", True, (180, 50, 220))
    screen.blit(
        prompt_text,
        (
            layout.screen_width / 2 - prompt_text.get_width() / 2,
            layout.screen_height / 2 - 80,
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

    start_y = layout.screen_height / 2
    spacing = 50

    center_x = layout.screen_width / 2
    col_name_x = center_x - 180
    col_val_x = center_x + 100

    selected_y = 0

    for i, (option, val) in enumerate(zip(options, values)):
        is_selected = i == index

        color = (0, 170, 255) if is_selected else (255, 255, 255)
        val_color = (230, 50, 50) if not val else (50, 230, 50)

        name_surf = design.font_24.render(option, True, color)
        val_surf = design.font_24.render(str(val), True, val_color)

        row_y = start_y + (i * spacing)

        screen.blit(name_surf, (col_name_x, row_y))
        screen.blit(val_surf, (col_val_x, row_y))

        if is_selected:
            selected_y = row_y

    pacman_img = pygame.transform.scale(design.mini_pacman_img, (24, 24))
    screen.blit(
        pacman_img,
        (
            col_name_x - 35,
            selected_y,
        ),
    )

    draw_esc(screen, layout, design)


def draw_instruction(
    screen: pygame.Surface, layout: ScreenLayout, design: Design
) -> None:
    draw_title(screen, layout, design)

    title_text = design.font_35.render("HOW TO PLAY", True, (255, 255, 0))
    screen.blit(
        title_text,
        (
            layout.screen_width / 2 - title_text.get_width() / 2,
            layout.screen_height / 2 - 80,
        ),
    )

    header_color = (0, 170, 255)
    text_color = (255, 255, 255)

    left_margin = layout.screen_width / 2 - layout.screen_width / 6
    current_y = layout.screen_height / 2 - 20
    line_spacing = 30

    def draw_section(header: str, lines: list[str]):
        nonlocal current_y

        header_surf = design.font_24.render(header, True, header_color)
        screen.blit(header_surf, (left_margin, current_y))
        current_y += line_spacing

        for line in lines:
            line_surf = design.font_24.render(line, True, text_color)
            screen.blit(line_surf, (left_margin, current_y))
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

    draw_esc(screen, layout, design)


def draw_esc(screen: pygame.Surface, layout: ScreenLayout, design: Design) -> None:
    prompt_text = design.font_24.render(
        "Press ESC to return to the menu", True, (255, 255, 255)
    )
    screen.blit(
        prompt_text,
        (
            layout.screen_width / 2 - prompt_text.get_width() / 2,
            layout.screen_height - 120,
        ),
    )


def draw_lose(screen: pygame.Surface, layout: ScreenLayout, design: Design) -> None:
    draw_title(screen, layout, design)
    # To finish