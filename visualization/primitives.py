import pygame


def draw_pixel(
    surface: pygame.Surface,
    x: int,
    y: int,
    color: tuple[int, int, int]
) -> None:
    """Draw a pixel at the specified coordinates.

    Args:
        surface: The Pygame surface on which to draw.
        x: Horizontal coordinate of the pixel.
        y: Vertical coordinate of the pixel.
        color: RGB color of the pixel.
    """
    width, height = surface.get_size()

    if not (0 <= x < width and 0 <= y < height):
        return

    surface.set_at((x, y), color)
