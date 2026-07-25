"""Data management for image pairs and annotations"""

import json
import logging
import os
from datetime import datetime
from typing import List, Optional
from pathlib import Path

from ..models.image_pair import ImagePair
from ..models.annotation import Annotation
from ..utils.file_utils import find_image_pairs, get_annotation_filename, get_mask_filename

logger = logging.getLogger(__name__)


class DataManager:
    """Manages image pairs, annotations, and dataset index"""

    def __init__(self, data_dir: str):
        """
        Initialize data manager

        Args:
            data_dir: Base directory for data storage (e.g., D:/Documents/QureAI_LungNodules/data)
        """
        self.data_dir = data_dir
        self.annotations_dir = os.path.join(data_dir, "annotations", "annotations")
        self.masks_dir = os.path.join(data_dir, "masks")
        self.index_path = os.path.join(data_dir, "annotations", "dataset_index.json")

        # Ensure directories exist
        os.makedirs(self.annotations_dir, exist_ok=True)
        os.makedirs(self.masks_dir, exist_ok=True)

        self.image_pairs: List[ImagePair] = []
        self.source_directory: Optional[str] = None

    def scan_dataset_folder(self, folder_path: str) -> List[ImagePair]:
        """
        Scan folder and create ImagePair objects

        Args:
            folder_path: Path to folder containing XR and CT images

        Returns:
            List of ImagePair objects
        """
        logger.info(f"Scanning dataset folder: {folder_path}")

        # Find matching pairs
        pairs_data = find_image_pairs(folder_path)

        # Create ImagePair objects
        image_pairs = []
        for pair_id, xr_path, ct_path in pairs_data:
            # Check if annotation exists
            annotation_path = os.path.join(self.annotations_dir, get_annotation_filename(pair_id))
            mask_path = os.path.join(self.masks_dir, get_mask_filename(pair_id))

            has_annotation = os.path.isfile(annotation_path)

            pair = ImagePair(
                pair_id=pair_id,
                xr_path=xr_path,
                ct_path=ct_path,
                mask_path=mask_path if os.path.isfile(mask_path) else None,
                annotation_path=annotation_path if has_annotation else None,
                has_annotation=has_annotation
            )
            image_pairs.append(pair)

        logger.info(f"Found {len(image_pairs)} image pairs ({sum(p.has_annotation for p in image_pairs)} annotated)")

        self.image_pairs = image_pairs
        self.source_directory = folder_path

        # Update index
        self.save_dataset_index()

        return image_pairs

    def load_annotation(self, pair_id: str) -> Optional[Annotation]:
        """
        Load annotation for a pair

        Args:
            pair_id: Pair identifier

        Returns:
            Annotation object or None if not found
        """
        annotation_path = os.path.join(self.annotations_dir, get_annotation_filename(pair_id))

        try:
            annotation = Annotation.load(annotation_path)
            logger.debug(f"Loaded annotation for pair {pair_id}")
            return annotation
        except FileNotFoundError:
            logger.debug(f"No annotation found for pair {pair_id}")
            return None
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON in annotation for pair {pair_id}: {e}")
            return None
        except Exception as e:
            logger.error(f"Error loading annotation for pair {pair_id}: {e}")
            return None

    def save_annotation(self, annotation: Annotation):
        """
        Save annotation

        Args:
            annotation: Annotation to save
        """
        annotation_path = os.path.join(self.annotations_dir, get_annotation_filename(annotation.pair_id))

        try:
            annotation.save(annotation_path)
            logger.info(f"Saved annotation for pair {annotation.pair_id}")

            # Update image pair
            for pair in self.image_pairs:
                if pair.pair_id == annotation.pair_id:
                    pair.has_annotation = True
                    pair.annotation_path = annotation_path
                    pair.mask_path = annotation.mask_path
                    break

            # Update index
            self.save_dataset_index()

        except Exception as e:
            logger.error(f"Error saving annotation for pair {annotation.pair_id}: {e}")
            raise

    def get_annotated_pairs(self) -> List[ImagePair]:
        """
        Get only annotated image pairs

        Returns:
            List of ImagePair objects with annotations
        """
        return [pair for pair in self.image_pairs if pair.has_annotation]

    def get_unannotated_pairs(self) -> List[ImagePair]:
        """
        Get unannotated image pairs

        Returns:
            List of ImagePair objects without annotations
        """
        return [pair for pair in self.image_pairs if not pair.has_annotation]

    def save_dataset_index(self):
        """Save dataset index JSON"""
        if not self.image_pairs:
            return

        index_data = {
            "version": "1.0",
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "source_directory": self.source_directory,
            "mask_directory": self.masks_dir,
            "total_pairs": len(self.image_pairs),
            "annotated_pairs": sum(1 for p in self.image_pairs if p.has_annotation),
            "image_pairs": [pair.to_dict() for pair in self.image_pairs]
        }

        try:
            with open(self.index_path, 'w') as f:
                json.dump(index_data, f, indent=2)
            logger.debug("Saved dataset index")
        except Exception as e:
            logger.error(f"Error saving dataset index: {e}")

    def load_dataset_index(self) -> bool:
        """
        Load dataset index

        Returns:
            True if loaded successfully, False otherwise
        """
        if not os.path.isfile(self.index_path):
            logger.debug("No dataset index found")
            return False

        try:
            with open(self.index_path, 'r') as f:
                data = json.load(f)

            self.source_directory = data.get("source_directory")
            self.image_pairs = [ImagePair.from_dict(p) for p in data.get("image_pairs", [])]

            logger.info(f"Loaded dataset index: {len(self.image_pairs)} pairs")
            return True

        except Exception as e:
            logger.error(f"Error loading dataset index: {e}")
            return False
