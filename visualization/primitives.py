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


def draw_line(
    surface: pygame.Surface,
    x0: int,
    y0: int,
    x1: int,
    y1: int,
    color: tuple[int, int, int]
) -> None:
    """Draw a line between two points using Bresenham's algorithm.

    Args:
        surface: The Pygame surface on which to draw.
        x0: Starting point X coordinate.
        y0: Starting point Y coordinate.
        x1: Ending point X coordinate.
        y1: Ending point Y coordinate.
        color: RGB color of the line.
    """
    dx = abs(x1 - x0)
    dy = -abs(y1 - y0)

    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1

    error = dx + dy

    while True:
        draw_pixel(surface, x0, y0, color)

        if x0 == x1 and y0 == y1:
            break

        e2 = 2 * error

        if e2 >= dy:
            error += dy
            x0 += sx

        if e2 <= dx:
            error += dx
            y0 += sy


def draw_circle(
    surface: pygame.Surface,
    center_x: int,
    center_y: int,
    radius: int,
    color: tuple[int, int, int]
) -> None:
    """Draw a filled circle using the circle equation.

    Args:
        surface: The Pygame surface on which to draw.
        center_x: Horizontal coordinate of the circle center.
        center_y: Vertical coordinate of the circle center.
        radius: Radius of the circle.
        color: RGB color of the circle.
    """
    if radius < 0:
        return

    radius_squared = radius * radius

    for y in range(center_y - radius, center_y + radius + 1):
        for x in range(center_x - radius, center_x + radius + 1):
            dx = x - center_x
            dy = y - center_y

            if dx * dx + dy * dy <= radius_squared:
                draw_pixel(surface, x, y, color)
