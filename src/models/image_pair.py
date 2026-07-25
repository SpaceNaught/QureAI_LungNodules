"""Image pair model representing XR and CT images"""

from typing import Optional


class ImagePair:
    """Represents a pair of X-ray and CT images"""

    def __init__(self, pair_id: str, xr_path: str, ct_path: str,
                 mask_path: Optional[str] = None,
                 annotation_path: Optional[str] = None,
                 has_annotation: bool = False):
        """
        Initialize image pair

        Args:
            pair_id: Unique identifier for this pair
            xr_path: Full path to X-ray image
            ct_path: Full path to CT image
            mask_path: Full path to mask image (if exists)
            annotation_path: Full path to annotation JSON (if exists)
            has_annotation: Whether this pair has been annotated
        """
        self.pair_id = pair_id
        self.xr_path = xr_path
        self.ct_path = ct_path
        self.mask_path = mask_path
        self.annotation_path = annotation_path
        self.has_annotation = has_annotation

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization"""
        import os
        return {
            "pair_id": self.pair_id,
            "xr_filename": os.path.basename(self.xr_path),
            "ct_filename": os.path.basename(self.ct_path),
            "xr_path": self.xr_path,
            "ct_path": self.ct_path,
            "mask_filename": os.path.basename(self.mask_path) if self.mask_path else None,
            "mask_path": self.mask_path,
            "annotation_path": self.annotation_path,
            "has_annotation": self.has_annotation,
            "annotated_at": None  # Will be set when annotation is saved
        }

    @staticmethod
    def from_dict(data: dict) -> 'ImagePair':
        """Create ImagePair from dictionary"""
        return ImagePair(
            pair_id=data["pair_id"],
            xr_path=data["xr_path"],
            ct_path=data["ct_path"],
            mask_path=data.get("mask_path"),
            annotation_path=data.get("annotation_path"),
            has_annotation=data.get("has_annotation", False)
        )

    def __str__(self) -> str:
        status = "annotated" if self.has_annotation else "not annotated"
        return f"ImagePair(id={self.pair_id}, {status})"

    def __repr__(self) -> str:
        return self.__str__()
