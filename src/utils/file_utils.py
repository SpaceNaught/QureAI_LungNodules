"""File utility functions"""

import os
import re
from typing import List, Tuple, Optional


def find_image_pairs(directory: str) -> List[Tuple[str, str, str]]:
    """
    Scan directory and match XR_### with CT_### pairs

    Args:
        directory: Path to directory containing images

    Returns:
        List of tuples: (pair_id, xr_path, ct_path)
    """
    xr_files = {}  # {pair_id: filepath}
    ct_files = {}  # {pair_id: filepath}

    if not os.path.isdir(directory):
        return []

    for filename in os.listdir(directory):
        # Only match XR_### (not PXR_###) and CT_### (not ACT_###)
        xr_match = re.match(r'^XR_(\d+)\.(jpg|png)$', filename, re.IGNORECASE)
        ct_match = re.match(r'^CT_(\d+)\.(png|jpg)$', filename, re.IGNORECASE)

        if xr_match:
            pair_id = xr_match.group(1)
            xr_files[pair_id] = os.path.join(directory, filename)
        elif ct_match:
            pair_id = ct_match.group(1)
            ct_files[pair_id] = os.path.join(directory, filename)

    # Match pairs by ID (only pairs with both XR and CT)
    pairs = []
    for pair_id in sorted(set(xr_files.keys()) & set(ct_files.keys())):
        pairs.append((pair_id, xr_files[pair_id], ct_files[pair_id]))

    return pairs


def get_pair_id_from_filename(filename: str) -> Optional[str]:
    """
    Extract pair ID from filename

    Args:
        filename: Image filename (e.g., "XR_123.jpg" or "CT_123.png")

    Returns:
        Pair ID (e.g., "123") or None if not matched
    """
    match = re.match(r'^(XR|CT)_(\d+)\.(jpg|png)$', filename, re.IGNORECASE)
    if match:
        return match.group(2)
    return None


def validate_image_file(filepath: str) -> bool:
    """
    Check if file exists and is a valid image

    Args:
        filepath: Path to image file

    Returns:
        True if file exists and has valid extension
    """
    if not os.path.isfile(filepath):
        return False

    valid_extensions = {'.jpg', '.jpeg', '.png'}
    _, ext = os.path.splitext(filepath.lower())
    return ext in valid_extensions


def ensure_directory(path: str):
    """
    Ensure directory exists, create if needed

    Args:
        path: Directory path
    """
    os.makedirs(path, exist_ok=True)


def get_annotation_filename(pair_id: str) -> str:
    """
    Get annotation filename for a pair ID

    Args:
        pair_id: Pair identifier

    Returns:
        Annotation filename (e.g., "XR_123.json")
    """
    return f"XR_{pair_id}.json"


def get_mask_filename(pair_id: str) -> str:
    """
    Get mask filename for a pair ID

    Args:
        pair_id: Pair identifier

    Returns:
        Mask filename (e.g., "nodulemask_123.png")
    """
    return f"nodulemask_{pair_id}.png"
