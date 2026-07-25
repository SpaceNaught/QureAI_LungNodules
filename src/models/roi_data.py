"""ROI (Region of Interest) data model for circular nodule annotations"""

import math
from typing import Dict, Tuple


class ROIData:
    """Represents a circular Region of Interest"""

    def __init__(self, center_x: float, center_y: float, radius: float,
                 image_width: int, image_height: int):
        """
        Initialize ROI data

        Args:
            center_x: X coordinate of circle center (in image pixels)
            center_y: Y coordinate of circle center (in image pixels)
            radius: Radius of circle (in image pixels)
            image_width: Width of source image
            image_height: Height of source image
        """
        self.center_x = center_x
        self.center_y = center_y
        self.radius = radius
        self.image_width = image_width
        self.image_height = image_height

    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization"""
        return {
            "type": "circle",
            "center_x": self.center_x,
            "center_y": self.center_y,
            "radius": self.radius,
            "image_width": self.image_width,
            "image_height": self.image_height
        }

    @staticmethod
    def from_dict(data: Dict) -> 'ROIData':
        """Create ROIData from dictionary"""
        return ROIData(
            center_x=data["center_x"],
            center_y=data["center_y"],
            radius=data["radius"],
            image_width=data["image_width"],
            image_height=data["image_height"]
        )

    def is_valid(self) -> bool:
        """Check if ROI is within image bounds"""
        if self.radius <= 0:
            return False

        # Check if circle is within image bounds
        if (self.center_x - self.radius < 0 or
            self.center_x + self.radius > self.image_width or
            self.center_y - self.radius < 0 or
            self.center_y + self.radius > self.image_height):
            return False

        return True

    def contains_point(self, x: float, y: float) -> bool:
        """
        Check if a point is inside this circular ROI

        Args:
            x: X coordinate of point (in image pixels)
            y: Y coordinate of point (in image pixels)

        Returns:
            True if point is inside circle, False otherwise
        """
        distance_squared = (x - self.center_x) ** 2 + (y - self.center_y) ** 2
        return distance_squared <= self.radius ** 2

    def get_bounding_box(self) -> Tuple[int, int, int, int]:
        """
        Get bounding box of the ROI

        Returns:
            Tuple of (min_x, min_y, max_x, max_y)
        """
        min_x = max(0, int(self.center_x - self.radius))
        min_y = max(0, int(self.center_y - self.radius))
        max_x = min(self.image_width, int(self.center_x + self.radius))
        max_y = min(self.image_height, int(self.center_y + self.radius))
        return (min_x, min_y, max_x, max_y)

    def __str__(self) -> str:
        return f"ROI(center=({self.center_x:.1f}, {self.center_y:.1f}), radius={self.radius:.1f})"
