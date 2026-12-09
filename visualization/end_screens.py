import pygame

from visualization.draw import draw_title
from visualization.visual_data import ScreenLayout, BaseLayout, Images
from visualization.bitmap_font import draw_text
from game.animation import SpriteAnimator
from visualization.assets import GameAssets
from visualization.primitives import scale_image


class EndAnimation:
    def __init__(self, layout: ScreenLayout, assets: GameAssets) -> None:
        self.layout = layout
        self.assets = assets
        self.timer = 0.0

        self.center_x = layout.screen_width / 2
        self.y_pos = layout.screen_height / 2 - 50

        self.start_pacman_x = self.center_x - 400
        self.pacman_x = self.start_pacman_x
        self.spawn_x = self.center_x - 500

        self.ghost_data = [
            {
                "name": "RedGhost",
                "appear_delay": 0.0,
                "eaten": False,
                "active": False
            },
            {
                "name": "BlueGhost",
                "appear_delay": 0.4,
                "eaten": False,
                "active": False
            },
            {
                "name": "PinkGhost",
                "appear_delay": 0.8,
                "eaten": False,
                "active": False
            },
            {
                "name": "OrangeGhost",
                "appear_delay": 1.2,
                "eaten": False,
                "active": False
            },
        ]

        for ghost in self.ghost_data:
            ghost["x"] = self.spawn_x

            ghost["animator"] = SpriteAnimator(
                assets.ghost_sprites[ghost["name"]],
                frame_duration=0.15,
                animation_type="simple"
            )
            ghost["animator"].update("RIGHT", moving=False, delta_time=0.0)

            ghost["frightened_animator"] = SpriteAnimator(
                assets.ghost_sprites[ghost["name"]],
                frame_duration=0.15,
                animation_type="simple"
            )
            ghost["frightened_animator"].update(
                "FRIGHTENED",
                moving=False,
                delta_time=0.0
            )

        self.pacman_animator = SpriteAnimator(
            assets.player_sprites,
            frame_duration=0.1,
            animation_type="pingpong"
        )
        self.pacman_animator.update("RIGHT", moving=False, delta_time=0.0)

    def update(self, delta_time: float) -> None:
        self.timer += delta_time

        loop_duration = 8.0
        if self.timer >= loop_duration:
            self.timer = 0.0
            self.pacman_x = self.start_pacman_x
            for ghost in self.ghost_data:
                ghost["x"] = self.spawn_x
                ghost["eaten"] = False
                ghost["active"] = False

        if self.timer < 4.5:
            self.pacman_x += 200 * delta_time
            self.pacman_animator.update(
                "RIGHT",
                moving=True,
                delta_time=delta_time
            )

            for ghost in self.ghost_data:
                if self.timer >= ghost["appear_delay"]:
                    ghost["active"] = True

                if ghost["active"]:
                    ghost["x"] += 195 * delta_time
                    ghost["animator"].update(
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
                if ghost["active"] and not ghost["eaten"]:
                    ghost["x"] -= 180 * delta_time
                    ghost["frightened_animator"].update(
                        "FRIGHTENED",
                        moving=True,
                        delta_time=delta_time
                    )

                    if self.pacman_x <= ghost["x"] + 15:
                        ghost["eaten"] = True

    def draw(self, screen: pygame.Surface) -> None:
        size = 60

        pacman_sprite = self.pacman_animator.get_current_frame()
        pacman_surface = scale_image(pacman_sprite, size, size)

        if self.timer < 4.5:
            for ghost in self.ghost_data:
                if ghost["active"] and not ghost["eaten"]:
                    anim = ghost["animator"]
                    ghost_sprite = anim.get_current_frame()
                    ghost_surface = scale_image(ghost_sprite, size, size)
                    screen.blit(ghost_surface, (ghost["x"], self.y_pos))

            screen.blit(pacman_surface, (self.pacman_x, self.y_pos))
        else:
            for ghost in self.ghost_data:
                if ghost["active"] and not ghost["eaten"]:
                    ghost_sprite = (
                        ghost["frightened_animator"].get_current_frame()
                    )
                    ghost_surface = scale_image(ghost_sprite, size, size)
                    screen.blit(ghost_surface, (ghost["x"], self.y_pos))
            screen.blit(pacman_surface, (self.pacman_x, self.y_pos))


def end_screen(
    screen: pygame.Surface,
    layout: BaseLayout,
    images: Images,
    player_name: str,
    result: bool
) -> None:
    draw_title(screen, layout, images)

    title_text = "GAME OVER" if not result else "CONGRATULATIONS, YOU WIN!"
    title_x = int(layout.screen_width / 2 - len(title_text) * 14)
    draw_text(
        screen,
        title_text,
        title_x,
        int(layout.screen_height / 2 - 100),
        (255, 0, 0),
        5
    )

    prompt = f"Enter your name: {player_name}_"
    text_x = int(layout.screen_width / 2 - len(prompt) * 8)
    text_y = int(layout.screen_height / 2 + 50)

    draw_text(screen, prompt, text_x, text_y, (255, 255, 255), 3)
