"""Annotation model combining ROI and difficulty rating"""

import json
from datetime import datetime
from typing import Dict, Optional
from pathlib import Path

from .roi_data import ROIData


class Annotation:
    """Represents a complete annotation (ROI + difficulty + metadata)"""

    def __init__(self, pair_id: str, roi: ROIData, difficulty: int,
                 xr_filename: str, ct_filename: str,
                 mask_filename: Optional[str] = None,
                 mask_path: Optional[str] = None,
                 created_at: Optional[str] = None,
                 updated_at: Optional[str] = None):
        """
        Initialize annotation

        Args:
            pair_id: Identifier for the image pair
            roi: ROI data
            difficulty: Difficulty rating (1-5 stars)
            xr_filename: Name of X-ray file
            ct_filename: Name of CT file
            mask_filename: Name of mask file
            mask_path: Full path to mask file
            created_at: ISO timestamp of creation
            updated_at: ISO timestamp of last update
        """
        self.pair_id = pair_id
        self.roi = roi
        self.difficulty = difficulty
        self.xr_filename = xr_filename
        self.ct_filename = ct_filename
        self.mask_filename = mask_filename
        self.mask_path = mask_path
        self.created_at = created_at or datetime.now().isoformat()
        self.updated_at = updated_at or datetime.now().isoformat()

    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization"""
        return {
            "version": "1.0",
            "pair_id": self.pair_id,
            "xr_filename": self.xr_filename,
            "ct_filename": self.ct_filename,
            "roi": self.roi.to_dict(),
            "mask_filename": self.mask_filename,
            "mask_path": self.mask_path,
            "difficulty": self.difficulty,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }

    @staticmethod
    def from_dict(data: Dict) -> 'Annotation':
        """Create Annotation from dictionary"""
        roi = ROIData.from_dict(data["roi"])
        return Annotation(
            pair_id=data["pair_id"],
            roi=roi,
            difficulty=data["difficulty"],
            xr_filename=data["xr_filename"],
            ct_filename=data["ct_filename"],
            mask_filename=data.get("mask_filename"),
            mask_path=data.get("mask_path"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at")
        )

    def save(self, filepath: str):
        """
        Save annotation to JSON file

        Args:
            filepath: Path to save JSON file
        """
        # Update timestamp
        self.updated_at = datetime.now().isoformat()

        # Ensure directory exists
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)

        # Write JSON
        with open(filepath, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)

    @staticmethod
    def load(filepath: str) -> 'Annotation':
        """
        Load annotation from JSON file

        Args:
            filepath: Path to JSON file

        Returns:
            Annotation object

        Raises:
            FileNotFoundError: If file doesn't exist
            json.JSONDecodeError: If file is not valid JSON
        """
        with open(filepath, 'r') as f:
            data = json.load(f)
        return Annotation.from_dict(data)

    def is_valid(self) -> bool:
        """Check if annotation is valid"""
        if not self.roi.is_valid():
            return False
        if self.difficulty < 1 or self.difficulty > 5:
            return False
        return True

    def __str__(self) -> str:
        return f"Annotation(pair_id={self.pair_id}, difficulty={self.difficulty}, roi={self.roi})"
