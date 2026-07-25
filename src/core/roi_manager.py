"""ROI mask creation and management"""

import logging
import numpy as np
from PIL import Image
from typing import Tuple

from ..models.roi_data import ROIData

logger = logging.getLogger(__name__)


class ROIManager:
    """Manages ROI mask creation and storage"""

    @staticmethod
    def create_mask_image(roi: ROIData, image_shape: Tuple[int, int]) -> np.ndarray:
        """
        Create binary mask image from ROI data

        Args:
            roi: ROIData object with circle parameters
            image_shape: (height, width) of original image

        Returns:
            Binary mask as numpy array (0 or 255)
        """
        height, width = image_shape
        mask = np.zeros((height, width), dtype=np.uint8)

        # Create coordinate grids
        y, x = np.ogrid[:height, :width]

        # Calculate distance from center
        dist_from_center = np.sqrt((x - roi.center_x)**2 + (y - roi.center_y)**2)

        # Set pixels inside circle to 255
        mask[dist_from_center <= roi.radius] = 255

        return mask

    @staticmethod
    def save_mask(roi: ROIData, image_shape: Tuple[int, int], output_path: str):
        """
        Save mask as PNG image

        Args:
            roi: ROIData object
            image_shape: (height, width) of original image
            output_path: Path to save mask PNG
        """
        try:
            mask = ROIManager.create_mask_image(roi, image_shape)

            # Save using Pillow
            mask_image = Image.fromarray(mask, mode='L')
            mask_image.save(output_path, 'PNG')

            logger.info(f"Saved mask to {output_path}")

        except Exception as e:
            logger.error(f"Error saving mask to {output_path}: {e}")
            raise

    @staticmethod
    def load_mask(mask_path: str) -> np.ndarray:
        """
        Load mask from PNG file

        Args:
            mask_path: Path to mask PNG file

        Returns:
            Mask as numpy array
        """
        try:
            mask_image = Image.open(mask_path).convert('L')
            return np.array(mask_image)
        except Exception as e:
            logger.error(f"Error loading mask from {mask_path}: {e}")
            raise
