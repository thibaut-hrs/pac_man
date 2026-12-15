from utils.check_wall import _has_W_wall, _has_S_wall, _has_N_wall, _has_E_wall
from game.ghosts import Ghost
from visualization.visual_data import ScreenLayout, BaseLayout, Images
from game.player import Player
from visualization.assets import GameAssets
import pygame
import random
from visualization.primitives import draw_line, draw_rectangle, scale_image
from visualization.bitmap_font import draw_text
import math
import time
import textwrap


GLYPH_WIDTH = 5
GLYPH_HEIGHT = 7


def draw_maze(
    screen: pygame.Surface,
    layout: ScreenLayout,
    maze: list[list[int]],
    color: tuple[int, int, int] = (0, 128, 0),
) -> None:
    """Draw the maze walls.

    Args:
        screen: The Pygame surface on which to draw.
        layout: Layout information used to position the maze.
        maze: The maze structure
        color: RGB color for the walls.
    """
    lay = layout

    for row in range(lay.row_len):
        for col in range(lay.col_len):
            x = lay.offset_x + lay.cell_size * col
            y = lay.offset_y + lay.cell_size * row

            if _has_N_wall(maze[row][col]):
                draw_line(
                    screen,
                    int(x),
                    int(y),
                    int(x + lay.cell_size),
                    int(y),
                    color,
                    thickness=layout.line_size
                )

            if _has_S_wall(maze[row][col]):
                draw_line(
                    screen,
                    int(x),
                    int(y + lay.cell_size),
                    int(x + lay.cell_size),
                    int(y + lay.cell_size),
                    color,
                    thickness=layout.line_size
                )

            if _has_W_wall(maze[row][col]):
                draw_line(
                    screen,
                    int(x),
                    int(y),
                    int(x),
                    int(y + lay.cell_size),
                    color,
                    thickness=layout.line_size
                )

            if _has_E_wall(maze[row][col]):
                draw_line(
                    screen,
                    int(x + lay.cell_size),
                    int(y),
                    int(x + lay.cell_size),
                    int(y + lay.cell_size),
                    color,
                    thickness=layout.line_size
                )


def draw_score(
    screen: pygame.Surface,
    score: int,
) -> None:
    """Draw the current score in the upper-left corner of the screen.

    Args:
        screen: The Pygame surface on which to draw.
        score: The current player score.
    """
    text = str(score)
    if len(text) > 9:
        text = text[:9] + "..."
    draw_text(
        screen,
        f"Score: {text}",
        20, 20,
        (255, 255, 255),
        scale=4
    )


def draw_timer(
    screen: pygame.Surface,
    timer: int,
) -> None:
    """Draw the timer with a blinking warning when time is running out.

    Args:
        screen: The Pygame surface on which to draw.
        timer: Time in seconds before the end of the game
    """

    color = (255, 255, 255)

    if timer <= 30:
        # Blink every 500 ms, every 200 ms below 20 seconds,
        # or 100 ms below 10 seconds.
        blink_interval = 200 if timer < 20 else 500
        if timer < 10:
            blink_interval = 100

        blink_phase = (
            pygame.time.get_ticks() // blink_interval
        ) % 2

        if blink_phase == 0:
            color = (255, 0, 0)

    draw_text(
        screen,
        f"Timer: {timer}",
        20, 80,
        color,
        scale=4
    )


def draw_level(
    screen: pygame.Surface,
    level: int,
    layout: ScreenLayout,
) -> None:
    """Display the current level number in the upper-right corner.

    Args:
        screen: The Pygame surface on which to draw.
        level: The current level number.
        layout: Layout information used to position the text.
    """
    draw_text(
        screen,
        f"Level: {level}",
        layout.screen_width - 230, 20,
        (0, 170, 255),
        scale=4
    )


def draw_start_message(
    screen: pygame.Surface,
    layout: ScreenLayout,
) -> None:
    """Display a message while waiting for the first player movement.

    Args:
        screen: The Pygame surface on which to draw.
        layout: Layout information used to position the text.
    """
    message = "Move to start the level"
    scale = 3

    text_width = len(message) * 6 * scale - scale
    x = int((layout.screen_width - text_width) / 2)
    y = max(10, int(layout.offset_y - 35))

    draw_text(
        screen,
        message,
        x,
        y,
        (255, 255, 0),
        scale=scale,
    )


def draw_key_info(
    screen: pygame.Surface,
    layout: ScreenLayout,
    skip_cheat: bool = False,
    color: tuple[int, int, int] = (0, 130, 210)
) -> None:
    """Display the keyboard shortcuts available during gameplay.

    Optionally displays the level-skip shortcut when cheat mode allows it.

    Args:
        screen: The Pygame surface on which to draw.
        layout: Layout information used to position the text.
        skip_cheat: Whether to display the level-skip shortcut.
        color: RGB color used for the shortcut text.
    """
    draw_text(
        screen,
        "p: pause menu",
        layout.screen_width - 200, 90,
        color,
        scale=2
    )
    draw_text(
        screen,
        "esc: main menu",
        layout.screen_width - 200, 120,
        color,
        scale=2
    )

    if skip_cheat:
        draw_text(
            screen,
            "n: skip level",
            layout.screen_width - 200, 150,
            color,
            scale=2
        )


def draw_lives(
    screen: pygame.Surface,
    layout: ScreenLayout,
    images: Images,
    lives: float,
    start_lives: float,
) -> None:
    """Draw the remaining lives, including half hearts.

    Args:
        screen: The Pygame surface on which to draw.
        layout: Layout information used to position the text.
        images: Collection of graphical assets containing the title image.
        lives: Current number of lives for the player
        start_lives: Number of starting lives
    """

    size = int(layout.cell_size * 0.85)

    max_hearts = math.ceil(max(start_lives, lives))
    if max_hearts > 20:
        max_hearts = 20
    for i in range(max_hearts):
        x = int(
            layout.cell_size
            + i * (size * 0.6 + layout.cell_size / 3)
        )

        float_offset = math.sin(time.perf_counter() * 7 + i * 2) * 5
        y = int(layout.screen_height - layout.cell_size + float_offset)

        if lives >= i + 1:
            heart_image = images.heart
        elif lives >= i + 0.5:
            heart_image = images.half_heart
        else:
            heart_image = images.empty_heart

        heart = scale_image(heart_image, size, size)
        screen.blit(heart, (x, y))


def draw_ghosts(
    screen: pygame.Surface,
    ghosts: list[Ghost],
    layout: ScreenLayout,
    player: Player,
    delta_time: float,
    freeze: bool
) -> None:
    """Update and draw all ghosts according to their individual behaviors.

    Each ghost receives a target position based on its AI behavior.
    When movement is frozen, their positions are preserved but they
    are still drawn.

    Args:
        screen: The Pygame surface on which to draw.
        ghosts: The four ghosts participating in the current level.
        layout: Maze layout used to position the ghosts.
        player: Player whose position and direction influence ghost AI.
        delta_time: Time elapsed since the previous frame, in seconds.
        freeze: Whether ghost movement and state updates are paused.
    """
    red_ghost = ghosts[0]
    blue_ghost = ghosts[1]
    pink_ghost = ghosts[2]
    orange_ghost = ghosts[3]

    if not freeze:
        # Red Ghost: targets the player
        red_ghost.update(
            player.col,
            player.row,
            delta_time
        )

        # Blue Ghost: targets a position based on Red Ghost
        blue_ghost.update(
            player.col + (player.col - red_ghost.col),
            player.row + (player.row - red_ghost.row),
            delta_time
        )

        # Pink Ghost: targets a position ahead of the player
        dx, dy = 0, 0

        if player.direction == "UP":
            dy = -4
        elif player.direction == "DOWN":
            dy = 4
        elif player.direction == "LEFT":
            dx = -4
        elif player.direction == "RIGHT":
            dx = 4

        pink_ghost.update(
            player.col + dx,
            player.row + dy,
            delta_time
        )

        # Orange Ghost: targets the player or a random corner
        distance = (
            (orange_ghost.col - player.col) ** 2
            + (orange_ghost.row - player.row) ** 2
        ) ** 0.5

        orange_ghost.update(
            player.col if distance > 4 else random.choice((0, layout.col_len)),
            player.row if distance > 4 else random.choice((0, layout.row_len)),
            delta_time
        )

    # Draw all ghosts after updating their states
    for ghost in ghosts:
        ghost.draw(screen, layout)


def draw_title(
    screen: pygame.Surface,
    layout: BaseLayout,
    images: Images
) -> None:
    """Draw the game title at the top of the screen.

    Args:
        screen: The Pygame surface on which to draw.
        layout: Layout information used to position the title.
        images: Collection of graphical assets containing the title image.
    """
    title_img = scale_image(
        images.title_img,
        int(layout.screen_width / 3),
        int(layout.screen_height / 6)
    )
    screen.blit(
        title_img,
        (
            layout.screen_width / 2 - layout.screen_width / 6,
            layout.screen_height / 2 - 350,
        ),
    )


def draw_pause(
    screen: pygame.Surface,
    layout: BaseLayout,
    images: Images,
    index: int
) -> None:
    """Draw the pause menu and highlight the currently selected option.

    The menu provides options to resume the game, access cheats,
    or return to the main menu.

    Args:
        screen: The Pygame surface on which to draw.
        layout: Layout information used to position the menu.
        images: Collection of graphical assets used by the menu.
        index: Index of the currently selected menu option.
    """
    draw_title(screen, layout, images)

    box_y = draw_rectangle(screen, layout, box_height=350, y_decentering=-40)

    options = ["Resume the game", "Cheats", "Main menu"]
    center_x = int(layout.screen_width / 2)

    col_name_x = center_x - 110

    start_y = box_y + 65
    spacing = 60

    selected_y = start_y
    for i, option in enumerate(options):
        is_selected = i == index

        color = (0, 170, 255) if is_selected else (255, 255, 255)
        size = 3 if is_selected else 2
        row_y = start_y + (i * spacing)

        draw_text(screen, option, col_name_x, row_y, color, size)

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


def draw_nextlevel_screen(
    screen: pygame.Surface,
    layout: BaseLayout,
    images: Images
) -> None:
    """Display the transition screen after completing a level.

    Args:
        screen: The Pygame surface on which to draw.
        layout: Layout information used to position the screen elements.
        images: Collection of graphical assets used by the screen.
    """
    draw_title(screen, layout, images)

    box_y = draw_rectangle(screen, layout)

    center_x = int(layout.screen_width / 2)

    start_y = box_y + 65

    text = "CONGRATULATIONS, YOU PASSED THIS LEVEL!"

    text_x = int(center_x - len(text) * 9)

    draw_text(screen, text, text_x, start_y, (0, 170, 255), 3)

    button_text = "Press ENTER to continue"
    draw_text(
        screen,
        button_text,
        center_x - len(button_text) * 6,
        box_y + 150,
        (0, 170, 255),
        scale=2,
    )


def draw_new_collectible_screen(
    screen: pygame.Surface,
    layout: BaseLayout,
    images: Images,
    assets: GameAssets,
    collectible_name: str,
    collectible_index: int,
    total_collectibles: int,
) -> None:
    """Display an introduction screen for a newly unlocked collectible.

    Shows the collectible sprite, its description, and progression
    information when multiple collectibles are unlocked simultaneously.

    Args:
        screen: The Pygame surface on which to draw.
        layout: Layout information used to position the screen elements.
        images: Collection of graphical assets used by the screen.
        assets: Game assets containing the collectible sprites.
        collectible_name: Name identifying the newly unlocked collectible.
        collectible_index: Zero-based index of the current collectible.
        total_collectibles: Total number of newly unlocked collectibles.
    """
    draw_title(screen, layout, images)

    box_width = int(layout.screen_width * 0.40)
    box_height = 420

    box_x = (layout.screen_width - box_width) // 2
    box_y = draw_rectangle(
        screen,
        layout,
        box_height=470,
        box_width=1000,
        y_decentering=-125
    )

    center_x = layout.screen_width // 2

    # Block 1: Title
    title = "NEW COLLECTIBLE UNLOCKED!"
    draw_text(
        screen,
        title,
        center_x - len(title) * 9,
        box_y + 45,
        (0, 170, 255),
        scale=3,
    )

    # Block 2: Collectible image
    fruit_sprites = {
        "cherry": assets.cherry_sprites,
        "apple": assets.apple_sprites,
        "watermelon": assets.watermelon_sprites,
        "blueberry": assets.blueberry_sprites,
        "grape": assets.grape_sprites,
        "banana": assets.banana_sprites
    }

    sprite = fruit_sprites[collectible_name][0]
    sprite_size = 100
    sprite = scale_image(sprite, sprite_size, sprite_size)

    screen.blit(
        sprite,
        sprite.get_rect(
            center=(center_x, box_y + 160)
        ),
    )

    # Block 3: Description
    descriptions = {
        "cherry": textwrap.dedent("""
            Pacgums and ghosts are no longer the only way to earn points!

            This collectible may randomly appear at any time during the game.

            Make sure to pick it up to earn bonus points!
        """).strip(),
        "apple": textwrap.dedent("""
            Not bothered about the time limit yet?

            Well, it's just a matter of time, if I may say, but don't worry!

            This new collectible allows you to gain

            a few precious extra seconds.
        """).strip(),
        "watermelon": textwrap.dedent("""
            Have you noticed ? Ghosts are getting faster.

            And this is not the only bad news: It will get worse and worse!

            But you can do it too, eat a watermelon, gain speed!
        """).strip(),
        "blueberry": textwrap.dedent("""
            You can now regain your HP!

            But be careful, this collectible is rare.

            Pick a blueberry to regain half a heart.
        """).strip(),
        "grape": textwrap.dedent("""
            This is one that the ghosts are going to hate...

            This collectible gives you the opportunity to freeze the time!

            Pick a grape, and the ghost will freeze for a few seconds.
        """).strip(),
        "banana": textwrap.dedent("""
            Slipping past ghosts just got a whole lot smoother!

            Grab a banana for a temporary burst of speed

            and leave them eating your dust for a little while.
        """).strip(),
    }

    description = descriptions[collectible_name]
    description_lines = description.splitlines()

    line_height = (GLYPH_HEIGHT + 2) * 2

    for i, line in enumerate(description_lines):
        text_width = len(line) * (GLYPH_WIDTH + 1) * 2 - 2
        text_x = (layout.screen_width - text_width) // 2
        text_y = box_y + 245 + i * line_height

        draw_text(
            screen,
            line,
            text_x,
            text_y,
            (255, 255, 255),
            scale=2,
        )

    # Block 4: Continue
    button_text = "Press ENTER to continue"
    draw_text(
        screen,
        button_text,
        center_x - len(button_text) * 6,
        box_y + 400,
        (0, 170, 255),
        scale=2,
    )

    # Show progression when several collectibles are unlocked
    if total_collectibles > 1:
        progress = f"{collectible_index + 1}/{total_collectibles}"
        draw_text(
            screen,
            progress,
            box_x + box_width - 65,
            box_y + box_height - 35,
            (150, 150, 150),
            scale=1,
        )


def draw_fruit_collection(
    screen: pygame.Surface,
    layout: ScreenLayout,
    fruit_collection: dict[str, int],
    assets: GameAssets,
) -> None:
    """
    Draw unlocked fruits and their total
    collection counts above the maze.

    Args:
        screen: The Pygame surface on which to draw.
        layout: Layout information used to position the screen elements.
        fruit_collection: Each fruit and the number the player possesses.
        assets: Game assets containing the collectible sprites.
    """

    fruit_sprites = {
        "cherry": assets.cherry_sprites,
        "apple": assets.apple_sprites,
        "watermelon": assets.watermelon_sprites,
        "blueberry": assets.blueberry_sprites,
        "grape": assets.grape_sprites,
        "banana": assets.banana_sprites,
    }

    icon_size = max(20, int(layout.cell_size * 0.65))
    text_scale = 3
    text_height = 7 * text_scale
    item_gap = 45
    icon_text_gap = 8

    # Calculate the total width to center the entire collection.
    total_width = 0

    for fruit_name in fruit_sprites:
        if fruit_name not in fruit_collection:
            continue

        count_text = f":{fruit_collection[fruit_name]}"
        text_width = len(count_text) * 6 * text_scale
        total_width += icon_size + icon_text_gap + text_width

    if total_width == 0:
        return

    unlocked_count = len(fruit_collection)
    total_width += (unlocked_count - 1) * item_gap

    x = (layout.screen_width - total_width) // 2
    y = max(10, int(layout.offset_y - icon_size - 50))

    for fruit_name, sprites in fruit_sprites.items():
        if fruit_name not in fruit_collection:
            continue

        icon = scale_image(sprites[0], icon_size, icon_size)
        screen.blit(icon, (x, y))

        x += icon_size + icon_text_gap

        count_text = f":{fruit_collection[fruit_name]}"
        draw_text(
            screen,
            count_text,
            x,
            y + (icon_size - text_height) // 2,
            (255, 255, 255),
            scale=text_scale,
        )

        text_width = len(count_text) * 6 * text_scale
        x += text_width + item_gap


def draw_speeds(
    screen: pygame.Surface,
    layout: ScreenLayout,
    player_speed: float,
    base_player_speed: float,
    ghost_speed: float,
    base_ghost_speed: float,
) -> None:
    """Draw player and ghost speed percentages below the maze.

    Args:
        screen: The Pygame surface on which to draw.
        layout: Layout information used to position the screen elements.
        player_speed: The actual player speed.
        base_player_speed: The starting speed of the player.
        ghost_speed: Average actual ghost speed.
        base_ghost_speed: Average starting speed of the ghosts.
    """

    player_percentage = round(
        player_speed / base_player_speed * 100
    )
    ghost_percentage = round(
        ghost_speed / base_ghost_speed * 100
    )

    player_text = f"Player speed: {player_percentage}%"
    ghost_text = f"Ghosts speed: {ghost_percentage}%"

    scale = 3

    maze_width = layout.col_len * layout.cell_size
    maze_bottom = layout.offset_y + layout.row_len * layout.cell_size

    # Position each label in one half of the maze.
    player_width = len(player_text) * 6 * scale
    ghost_width = len(ghost_text) * 6 * scale

    player_x = int(
        layout.offset_x + maze_width / 4 - player_width / 2
    )
    ghost_x = int(
        layout.offset_x + 3 * maze_width / 4 - ghost_width / 2
    )

    y = int(maze_bottom + 30)

    draw_text(
        screen,
        player_text,
        player_x,
        y,
        (255, 255, 0),
        scale=scale,
    )

    draw_text(
        screen,
        ghost_text,
        ghost_x,
        y,
        (255, 255, 0),
        scale=scale,
    )


def draw_new_bat_screen(
    screen: pygame.Surface,
    layout: BaseLayout,
    images: Images,
    assets: GameAssets,
    bat_points: int
) -> None:
    """Display an introduction screen for the newly unlocked bat.

    Shows the bat sprite and explains its behavior and the reward
    obtained when the player catches it.

    Args:
        screen: Pygame surface on which the screen is drawn.
        layout: Layout information used to position the screen elements.
        images: Collection of graphical assets used by the interface.
        assets: Game assets containing the bat sprites.
    """
    draw_title(screen, layout, images)

    box_y = draw_rectangle(
        screen,
        layout,
        box_height=470,
        box_width=1000,
        y_decentering=-125,
    )

    center_x = layout.screen_width // 2

    # Block 1: Title
    title = "A NEW ENCOUNTER!"
    draw_text(
        screen,
        title,
        center_x - len(title) * 9,
        box_y + 45,
        (0, 170, 255),
        scale=3,
    )

    # Block 2: Bat image
    sprite = assets.bat_sprites["DOWN"][1]
    sprite = scale_image(sprite, 150, 150)

    screen.blit(
        sprite,
        sprite.get_rect(center=(center_x, box_y + 160)),
    )

    # Block 3: Description
    description = textwrap.dedent(f"""
        You avanced to the final level!

        And a new encounter has appeared....

        Unlike ghosts, this creature will try to escape from you.

        You can still collect all pacgums to finish the game,

        or catch it to hit the jackpot! ({bat_points} points)
    """).strip()

    description_lines = description.splitlines()

    line_height = (GLYPH_HEIGHT + 2) * 2

    for i, line in enumerate(description_lines):
        text_width = len(line) * (GLYPH_WIDTH + 1) * 2 - 2
        text_x = (layout.screen_width - text_width) // 2
        text_y = box_y + 245 + i * line_height

        draw_text(
            screen,
            line,
            text_x,
            text_y,
            (255, 255, 255),
            scale=2,
        )

    # Block 4: Continue instruction
    text = "Press ENTER to continue"
    draw_text(
        screen,
        text,
        center_x - len(text) * 6,
        box_y + 435,
        (0, 170, 255),
        scale=2,
    )
