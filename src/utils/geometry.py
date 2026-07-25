"""Geometric utility functions"""

import math
from typing import Tuple


def point_in_circle(px: float, py: float, cx: float, cy: float, r: float) -> bool:
    """
    Check if point is inside circle

    Args:
        px: X coordinate of point
        py: Y coordinate of point
        cx: X coordinate of circle center
        cy: Y coordinate of circle center
        r: Radius of circle

    Returns:
        True if point is inside or on the circle, False otherwise
    """
    distance_squared = (px - cx) ** 2 + (py - cy) ** 2
    radius_squared = r ** 2
    return distance_squared <= radius_squared


def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """
    Calculate Euclidean distance between two points

    Args:
        x1, y1: Coordinates of first point
        x2, y2: Coordinates of second point

    Returns:
        Distance between the points
    """
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def scale_coordinates(x: float, y: float,
                     from_size: Tuple[int, int],
                     to_size: Tuple[int, int]) -> Tuple[float, float]:
    """
    Scale coordinates from one image size to another

    Args:
        x, y: Coordinates in original space
        from_size: (width, height) of original space
        to_size: (width, height) of target space

    Returns:
        Scaled (x, y) coordinates
    """
    from_width, from_height = from_size
    to_width, to_height = to_size

    scale_x = to_width / from_width
    scale_y = to_height / from_height

    return (x * scale_x, y * scale_y)


def widget_to_image_coords(wx: float, wy: float,
                          display_offset_x: float, display_offset_y: float,
                          display_scale: float) -> Tuple[float, float]:
    """
    Convert widget (screen) coordinates to image coordinates

    Args:
        wx, wy: Widget coordinates
        display_offset_x, display_offset_y: Offset of image within widget
        display_scale: Scale factor (image pixels per widget pixel)

    Returns:
        Image coordinates (ix, iy)
    """
    ix = (wx - display_offset_x) / display_scale
    iy = (wy - display_offset_y) / display_scale
    return (ix, iy)


def image_to_widget_coords(ix: float, iy: float,
                          display_offset_x: float, display_offset_y: float,
                          display_scale: float) -> Tuple[float, float]:
    """
    Convert image coordinates to widget (screen) coordinates

    Args:
        ix, iy: Image coordinates
        display_offset_x, display_offset_y: Offset of image within widget
        display_scale: Scale factor (image pixels per widget pixel)

    Returns:
        Widget coordinates (wx, wy)
    """
    wx = ix * display_scale + display_offset_x
    wy = iy * display_scale + display_offset_y
    return (wx, wy)
