import pygame
from dataclasses import dataclass

from visualization.draw import draw_title
from visualization.visual_data import BaseLayout, Images
from visualization.bitmap_font import draw_text
from game.animation import SpriteAnimator
from visualization.assets import GameAssets
from visualization.primitives import scale_image


@dataclass
class GhostEndAnimation:
    """Store the animation state and properties of a end animationghost."""

    name: str
    appear_delay: float
    x: float
    eaten: bool
    active: bool
    animator: SpriteAnimator
    frightened_animator: SpriteAnimator


class EndAnimation:
    """Manage the animated sequence displayed on the end screen.

    The animation shows Pac-Man followed by the four ghosts.
    Pac-Man then turns around and eats the ghosts before the
    sequence restarts.
    """
    def __init__(self, layout: BaseLayout, assets: GameAssets) -> None:
        """Initialize the end-screen animation.

        Set up the animation positions, timers, Pac-Man animator,
        and ghost animators.

        Args:
            layout: Screen layout used to calculate animation positions.
            assets: Game assets containing Pac-Man and ghost sprites.
        """
        self.layout = layout
        self.assets = assets
        self.timer = 0.0

        self.center_x = layout.screen_width / 2
        self.y_pos = layout.screen_height / 2 - 50

        self.start_pacman_x = self.center_x - 400
        self.pacman_x = self.start_pacman_x
        self.spawn_x = self.center_x - 500

        self.ghost_data: list[GhostEndAnimation] = []

        ghost_config = [
            ("RedGhost", 0.0),
            ("BlueGhost", 0.4),
            ("PinkGhost", 0.8),
            ("OrangeGhost", 1.2),
        ]

        for name, appear_delay in ghost_config:
            animator = SpriteAnimator(
                assets.ghost_sprites[name],
                frame_duration=0.15,
                animation_type="simple"
            )
            animator.update("RIGHT", moving=False, delta_time=0.0)

            frightened_animator = SpriteAnimator(
                assets.ghost_sprites[name],
                frame_duration=0.15,
                animation_type="simple"
            )
            frightened_animator.update(
                "FRIGHTENED",
                moving=False,
                delta_time=0.0
            )

            self.ghost_data.append(
                GhostEndAnimation(
                    name=name,
                    appear_delay=appear_delay,
                    x=self.spawn_x,
                    eaten=False,
                    active=False,
                    animator=animator,
                    frightened_animator=frightened_animator
                )
            )

        self.pacman_animator = SpriteAnimator(
            assets.player_sprites,
            frame_duration=0.1,
            animation_type="pingpong"
        )
        self.pacman_animator.update("RIGHT", moving=False, delta_time=0.0)

    def update(self, delta_time: float) -> None:
        """Update the end-screen animation.

        Pac-Man initially moves to the right, followed by the ghosts.
        After a delay, Pac-Man turns around and eats the ghosts.
        The animation restarts after its loop duration.

        Args:
            delta_time: Time elapsed since the previous frame, in seconds.
        """
        self.timer += delta_time

        loop_duration = 8.0
        if self.timer >= loop_duration:
            self.timer = 0.0
            self.pacman_x = self.start_pacman_x

            for ghost in self.ghost_data:
                ghost.x = self.spawn_x
                ghost.eaten = False
                ghost.active = False

        if self.timer < 4.5:
            self.pacman_x += 200 * delta_time
            self.pacman_animator.update(
                "RIGHT",
                moving=True,
                delta_time=delta_time
            )

            for ghost in self.ghost_data:
                if self.timer >= ghost.appear_delay:
                    ghost.active = True

                if ghost.active:
                    ghost.x += 195 * delta_time
                    ghost.animator.update(
                        "RIGHT",
                        moving=True,
                        delta_time=delta_time
                    )
        else:
            self.pacman_x -= 280 * delta_time
            self.pacman_animator.update(
                "LEFT",
                moving=True,
                delta_time=delta_time
            )

            for ghost in self.ghost_data:
                if ghost.active and not ghost.eaten:
                    ghost.x -= 180 * delta_time
                    ghost.frightened_animator.update(
                        "FRIGHTENED",
                        moving=True,
                        delta_time=delta_time
                    )

                    if self.pacman_x <= ghost.x + 15:
                        ghost.eaten = True

    def draw(self, screen: pygame.Surface) -> None:
        """Draw Pac-Man and the ghosts on the end screen.

        The ghosts use their normal animations during the first phase
        and their frightened animations during the second phase.

        Args:
            screen: Pygame surface on which the animation is drawn.
        """
        size = 60

        pacman_sprite = self.pacman_animator.get_current_frame()
        pacman_surface = scale_image(pacman_sprite, size, size)

        if self.timer < 4.5:
            for ghost in self.ghost_data:
                if ghost.active and not ghost.eaten:
                    ghost_sprite = ghost.animator.get_current_frame()
                    ghost_surface = scale_image(ghost_sprite, size, size)
                    screen.blit(ghost_surface, (ghost.x, self.y_pos))

            screen.blit(pacman_surface, (self.pacman_x, self.y_pos))
        else:
            for ghost in self.ghost_data:
                if ghost.active and not ghost.eaten:
                    ghost_sprite = (
                        ghost.frightened_animator.get_current_frame()
                    )
                    ghost_surface = scale_image(ghost_sprite, size, size)
                    screen.blit(ghost_surface, (ghost.x, self.y_pos))

            screen.blit(pacman_surface, (self.pacman_x, self.y_pos))


def end_screen(
    screen: pygame.Surface,
    layout: BaseLayout,
    images: Images,
    player_name: str,
    score: int,
    result: bool
) -> None:
    """Draw the end screen and prompt the player to enter their name.

    Display either a game-over message or a victory message,
    followed by the player's name input prompt.

    Args:
        screen: Pygame surface on which the screen is drawn.
        layout: Screen layout used to position the eleme    nts.
        images: Images used by the screen title.
        player_name: Name currently entered by the player.
        result: True if the player won, False otherwise.
    """
    draw_title(screen, layout, images)

    title_text = "GAME OVER" if not result else "CONGRATULATIONS, YOU WIN!"
    title_color = (255, 0, 0) if not result else (0, 255, 0)
    title_x = int(layout.screen_width / 2 - len(title_text) * 14)
    draw_text(
        screen,
        title_text,
        title_x,
        int(layout.screen_height / 2 - 100),
        title_color,
        5
    )

    score_text = f"Your score: {score}"
    score_x = int(layout.screen_width / 2 - len(score_text) * 11)
    draw_text(
        screen,
        score_text,
        score_x,
        int(layout.screen_height / 2 + 50),
        (255, 255, 0),
        4
    )

    prompt = f"Enter your name: {player_name}_"
    text_x = int(layout.screen_width / 2 - len(prompt) * 8)
    text_y = int(layout.screen_height / 2 + 120)

    draw_text(screen, prompt, text_x, text_y, (255, 255, 255), 3)
