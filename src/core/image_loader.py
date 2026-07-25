"""Image loading and caching"""

import logging
from typing import Optional, Tuple
from PIL import Image
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.QtCore import Qt

logger = logging.getLogger(__name__)


class ImageLoader:
    """Handles loading and caching of images"""

    def __init__(self, cache_size: int = 10):
        """
        Initialize image loader

        Args:
            cache_size: Maximum number of images to cache
        """
        self.cache = {}  # {filepath: QPixmap}
        self.cache_order = []  # LRU tracking
        self.cache_size = cache_size

    def load_image(self, filepath: str) -> Optional[QPixmap]:
        """
        Load image from file

        Args:
            filepath: Path to image file

        Returns:
            QPixmap or None if loading fails
        """
        # Check cache first
        if filepath in self.cache:
            # Move to end (most recently used)
            self.cache_order.remove(filepath)
            self.cache_order.append(filepath)
            return self.cache[filepath]

        try:
            # Load with Pillow
            pil_image = Image.open(filepath)

            # Convert to RGB if needed (handles grayscale and RGBA)
            if pil_image.mode not in ('RGB', 'L'):
                pil_image = pil_image.convert('RGB')

            # Convert PIL Image to QPixmap
            pixmap = self._pil_to_pixmap(pil_image)

            # Add to cache
            self._add_to_cache(filepath, pixmap)

            logger.info(f"Loaded image: {filepath} ({pixmap.width()}x{pixmap.height()})")
            return pixmap

        except Exception as e:
            logger.error(f"Failed to load image {filepath}: {e}")
            return None

    def _pil_to_pixmap(self, pil_image: Image.Image) -> QPixmap:
        """
        Convert PIL Image to QPixmap

        Args:
            pil_image: PIL Image object

        Returns:
            QPixmap
        """
        # Convert PIL image to bytes
        if pil_image.mode == 'RGB':
            data = pil_image.tobytes('raw', 'RGB')
            qimage = QImage(data, pil_image.width, pil_image.height,
                           pil_image.width * 3, QImage.Format_RGB888)
        elif pil_image.mode == 'L':  # Grayscale
            data = pil_image.tobytes('raw', 'L')
            qimage = QImage(data, pil_image.width, pil_image.height,
                           pil_image.width, QImage.Format_Grayscale8)
        else:
            # Fallback: convert to RGB
            pil_image = pil_image.convert('RGB')
            data = pil_image.tobytes('raw', 'RGB')
            qimage = QImage(data, pil_image.width, pil_image.height,
                           pil_image.width * 3, QImage.Format_RGB888)

        return QPixmap.fromImage(qimage)

    def _add_to_cache(self, filepath: str, pixmap: QPixmap):
        """Add image to cache with LRU eviction"""
        # Remove oldest if cache full
        if len(self.cache) >= self.cache_size:
            oldest = self.cache_order.pop(0)
            del self.cache[oldest]

        self.cache[filepath] = pixmap
        self.cache_order.append(filepath)

    def clear_cache(self):
        """Clear all cached images"""
        self.cache.clear()
        self.cache_order.clear()

    def get_image_size(self, filepath: str) -> Optional[Tuple[int, int]]:
        """
        Get image dimensions without fully loading

        Args:
            filepath: Path to image file

        Returns:
            (width, height) tuple or None if failed
        """
        try:
            with Image.open(filepath) as img:
                return img.size
        except Exception as e:
            logger.error(f"Failed to get image size {filepath}: {e}")
            return None


# Global image loader instance
_image_loader = None


def get_image_loader() -> ImageLoader:
    """Get global image loader instance"""
    global _image_loader
    if _image_loader is None:
        _image_loader = ImageLoader()
    return _image_loader
