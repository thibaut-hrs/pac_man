import pygame


class SpriteAnimator:
    """Manage sprite animations for game entities."""

    def __init__(
        self,
        animations: dict[str, list[pygame.Surface]],
        frame_duration: float,
        animation_type: str = "simple",
    ) -> None:
        if not animations or any(not frames for frames in animations.values()):
            raise ValueError("Animations cannot be empty")

        if frame_duration <= 0:
            raise ValueError("Frame duration must be positive")

        if animation_type not in ("simple", "pingpong"):
            raise ValueError(f"Unknown animation type: {animation_type}")

        self.animations = animations
        self.frame_duration = frame_duration
        self.animation_type = animation_type

        self.current_animation: str | None = None
        self.current_frame = 0

        self.frame_order: list[int] = []
        self.animation_position = 0
        self.frame_timer = 0.0

    def build_frame_order(self, animation_name: str) -> list[int]:
        frames_count = len(self.animations[animation_name])

        frame_order = list(range(frames_count))

        if self.animation_type == "pingpong" and frames_count > 2:
            frame_order.extend(range(frames_count - 2, 0, -1))

        return frame_order

    def reset_animation(self) -> None:
        self.current_frame = 0
        self.animation_position = 0
        self.frame_timer = 0.0

    def update(
        self,
        animation_name: str,
        moving: bool,
        delta_time: float,
    ) -> None:
        if animation_name not in self.animations:
            raise ValueError(f"Unknown animation: {animation_name}")

        if animation_name != self.current_animation:
            self.current_animation = animation_name
            self.frame_order = self.build_frame_order(animation_name)
            self.reset_animation()

        if not moving:
            self.reset_animation()
            return

        self.frame_timer += delta_time

        while self.frame_timer >= self.frame_duration:
            self.frame_timer -= self.frame_duration

            self.animation_position += 1

            if self.animation_position >= len(self.frame_order):
                self.animation_position = 0

            self.current_frame = self.frame_order[self.animation_position]

    def get_current_frame(self) -> pygame.Surface:
        if self.current_animation is None:
            raise RuntimeError("No animation selected")

        return self.animations[self.current_animation][self.current_frame]
