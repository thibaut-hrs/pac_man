import pygame
import math
import numpy as np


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


# def scale_image(
#     source: pygame.Surface,
#     target_width: int,
#     target_height: int,
# ) -> pygame.Surface:
#     """Resize an image using nearest-neighbor interpolation."""

#     if target_width <= 0 or target_height <= 0:
#         raise ValueError("Target dimensions must be positive")

#     source_width, source_height = source.get_size()
#     bytes_per_pixel = source.get_bytesize()

#     if bytes_per_pixel not in (3, 4):
#         raise ValueError("Only 24-bit and 32-bit images are supported")

#     scaled_image = pygame.Surface(
#         (target_width, target_height),
#         depth=source.get_bitsize(),
#         masks=source.get_masks()
#     )

#     # Create arrays directly from the surfaces' pixel buffers
#     source_buffer = source.get_buffer()
#     target_buffer = scaled_image.get_buffer()

#     source_pixels = np.ndarray(
#         shape=(source_height, source_width, bytes_per_pixel),
#         dtype=np.uint8,
#         buffer=source_buffer,
#         strides=(
#             source.get_pitch(),
#             bytes_per_pixel,
#             1
#         )
#     )

#     target_pixels = np.ndarray(
#         shape=(target_height, target_width, bytes_per_pixel),
#         dtype=np.uint8,
#         buffer=target_buffer,
#         strides=(
#             scaled_image.get_pitch(),
#             bytes_per_pixel,
#             1
#         )
#     )

#     # Calculate source coordinates
#     x_indices = (
#         np.arange(target_width) * source_width // target_width
#     )

#     y_indices = (
#         np.arange(target_height) * source_height // target_height
#     )

#   # Resize the image using nearest-neighbor interpolation
#   target_pixels[:] = source_pixels[
#       y_indices[:, np.newaxis],
#   x_indices[np.newaxis, :],
#        :
#    ]
    

#     # Release the buffers and unlock the surfaces
#     del source_pixels, target_pixels
#     del source_buffer, target_buffer

#     return scaled_image

def scale_image(
    source: pygame.Surface,
    target_width: int,
    target_height: int,
) -> pygame.Surface:
    """Resize an image using nearest-neighbor interpolation and handle transparency."""

    if target_width <= 0 or target_height <= 0:
        raise ValueError("Target dimensions must be positive")

    source_width, source_height = source.get_size()
    bytes_per_pixel = source.get_bytesize()

    if bytes_per_pixel not in (3, 4):
        raise ValueError("Only 24-bit and 32-bit images are supported")

    scaled_image = pygame.Surface(
        (target_width, target_height),
        depth=source.get_bitsize(),
        masks=source.get_masks()
    )

    # Use a transparent key color (e.g., magenta) to fill the background initially
    transparent_key = (255, 0, 255)
    scaled_image.fill(transparent_key)
    scaled_image.set_colorkey(transparent_key)

    source_buffer = source.get_buffer()
    target_buffer = scaled_image.get_buffer()

    source_pixels = np.ndarray(
        shape=(source_height, source_width, bytes_per_pixel),
        dtype=np.uint8,
        buffer=source_buffer,
        strides=(source.get_pitch(), bytes_per_pixel, 1)
    )

    target_pixels = np.ndarray(
        shape=(target_height, target_width, bytes_per_pixel),
        dtype=np.uint8,
        buffer=target_buffer,
        strides=(scaled_image.get_pitch(), bytes_per_pixel, 1)
    )

    x_indices = (np.arange(target_width) * source_width // target_width)
    y_indices = (np.arange(target_height) * source_height // target_height)

    sampled_pixels = source_pixels[
        y_indices[:, np.newaxis],
        x_indices[np.newaxis, :],
        :
    ]

    if bytes_per_pixel == 4:
        # Check alpha channel: copy only pixels where alpha > 0
        alpha_mask = sampled_pixels[:, :, 3] > 0
        for c in range(3):  # Copy RGB channels only where visible
            target_pixels[:, :, c] = np.where(
                alpha_mask, 
                sampled_pixels[:, :, c], 
                target_pixels[:, :, c]
            )
    else:
        target_pixels[:] = sampled_pixels[:, :, :3]

    del source_pixels, target_pixels
    del source_buffer, target_buffer

    return scaled_image