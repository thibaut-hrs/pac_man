import pygame
import math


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
    surface.set_at((x, y), color)



def draw_line(
    surface: pygame.Surface,
    x0: int,
    y0: int,
    x1: int,
    y1: int,
    color: tuple[int, int, int],
    thickness: int = 1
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

    if thickness <= 0:
        return

    width, height = surface.get_size()
    offset = thickness // 2

    surface.lock()
    try:
        # Horizontal line
        if y0 == y1:
            start_x = max(0, min(x0, x1))
            end_x = min(width - 1, max(x0, x1))
            start_y = max(0, y0 - offset)
            end_y = min(height - 1, y0 + thickness - offset - 1)

            for y in range(start_y, end_y + 1):
                for x in range(start_x, end_x + 1):
                    surface.set_at((x, y), color)
            return

        # Vertical line
        if x0 == x1:
            start_y = max(0, min(y0, y1))
            end_y = min(height - 1, max(y0, y1))
            start_x = max(0, x0 - offset)
            end_x = min(width - 1, x0 + thickness - offset - 1)

            for x in range(start_x, end_x + 1):
                for y in range(start_y, end_y + 1):
                    surface.set_at((x, y), color)
            return

        # General line: Bresenham
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        error = dx + dy

        while True:
            for y in range(-offset, thickness - offset):
                for x in range(-offset, thickness - offset):
                    px = x0 + x
                    py = y0 + y

                    if 0 <= px < width and 0 <= py < height:
                        surface.set_at((px, py), color)

            if x0 == x1 and y0 == y1:
                break

            e2 = 2 * error

            if e2 >= dy:
                error += dy
                x0 += sx

            if e2 <= dx:
                error += dx
                y0 += sy
    finally:
        surface.unlock()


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

    width, height = surface.get_size()
    radius_squared = radius * radius

    surface.lock()
    try:
        for dy in range(-radius, radius + 1):
            dx = math.isqrt(radius_squared - dy * dy)

            y = center_y + dy
            if not 0 <= y < height:
                continue

            start_x = max(0, center_x - dx)
            end_x = min(width - 1, center_x + dx)

            for x in range(start_x, end_x + 1):
                surface.set_at((x, y), color)
    finally:
        surface.unlock()


def scale_image(
    source: pygame.Surface,
    target_width: int,
    target_height: int,
) -> pygame.Surface:
    """Resize an image using the nearest-neighbor interpolation method."""
    if target_width <= 0 or target_height <= 0:
        raise ValueError("Target dimensions must be positive")

    source_width, source_height = source.get_size()

    scaled_image = pygame.Surface((target_width, target_height))

    # Precompute the source coordinate corresponding to each destination pixel
    x_mapping = [
        (x * source_width) // target_width
        for x in range(target_width)
    ]
    y_mapping = [
        (y * source_height) // target_height
        for y in range(target_height)
    ]

    source.lock()
    scaled_image.lock()

    try:
        for y, source_y in enumerate(y_mapping):
            for x, source_x in enumerate(x_mapping):
                color = source.get_at((source_x, source_y))
                scaled_image.set_at((x, y), color)
    finally:
        scaled_image.unlock()
        source.unlock()

    return scaled_image
