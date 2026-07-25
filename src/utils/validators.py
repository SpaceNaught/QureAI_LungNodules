"""Data validation functions"""

from typing import Dict, Any


def validate_roi_data(roi: Dict[str, Any]) -> bool:
    """
    Validate ROI data dictionary

    Args:
        roi: ROI dictionary

    Returns:
        True if valid, False otherwise
    """
    required_fields = ["center_x", "center_y", "radius", "image_width", "image_height"]

    # Check all required fields present
    if not all(field in roi for field in required_fields):
        return False

    # Check types
    try:
        center_x = float(roi["center_x"])
        center_y = float(roi["center_y"])
        radius = float(roi["radius"])
        image_width = int(roi["image_width"])
        image_height = int(roi["image_height"])
    except (ValueError, TypeError):
        return False

    # Check values
    if radius <= 0:
        return False
    if image_width <= 0 or image_height <= 0:
        return False
    if center_x < 0 or center_x > image_width:
        return False
    if center_y < 0 or center_y > image_height:
        return False

    return True


def validate_annotation(annotation: Dict[str, Any]) -> bool:
    """
    Validate annotation dictionary

    Args:
        annotation: Annotation dictionary

    Returns:
        True if valid, False otherwise
    """
    required_fields = ["pair_id", "roi", "difficulty", "xr_filename", "ct_filename"]

    # Check all required fields present
    if not all(field in annotation for field in required_fields):
        return False

    # Validate ROI
    if not validate_roi_data(annotation["roi"]):
        return False

    # Validate difficulty
    try:
        difficulty = int(annotation["difficulty"])
        if difficulty < 1 or difficulty > 5:
            return False
    except (ValueError, TypeError):
        return False

    # Validate pair_id
    if not isinstance(annotation["pair_id"], str) or not annotation["pair_id"]:
        return False

    return True


def validate_session_data(session: Dict[str, Any]) -> bool:
    """
    Validate game session dictionary

    Args:
        session: Session dictionary

    Returns:
        True if valid, False otherwise
    """
    required_fields = ["session_id", "started_at", "current_score",
                      "questions_answered", "answered_questions", "results"]

    # Check all required fields present
    if not all(field in session for field in required_fields):
        return False

    # Validate types
    try:
        current_score = int(session["current_score"])
        questions_answered = int(session["questions_answered"])
        if current_score < 0 or questions_answered < 0:
            return False
        if current_score > questions_answered:
            return False
    except (ValueError, TypeError):
        return False

    # Validate lists
    if not isinstance(session["answered_questions"], list):
        return False
    if not isinstance(session["results"], list):
        return False

    return True
