"""Game session model for tracking progress and scores"""

import json
import random
from datetime import datetime
from typing import List, Dict, Optional
from pathlib import Path


class GameSession:
    """Represents a game session with progress and results"""

    def __init__(self, session_id: Optional[str] = None,
                 started_at: Optional[str] = None,
                 last_played_at: Optional[str] = None,
                 current_score: int = 0,
                 questions_answered: int = 0,
                 answered_questions: Optional[List[str]] = None,
                 results: Optional[List[Dict]] = None):
        """
        Initialize game session

        Args:
            session_id: Unique session identifier
            started_at: ISO timestamp of session start
            last_played_at: ISO timestamp of last activity
            current_score: Current score (number of correct answers)
            questions_answered: Total questions answered
            answered_questions: List of pair_ids that have been answered
            results: List of result dictionaries
        """
        self.session_id = session_id or f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.started_at = started_at or datetime.now().isoformat()
        self.last_played_at = last_played_at or datetime.now().isoformat()
        self.current_score = current_score
        self.questions_answered = questions_answered
        self.answered_questions = answered_questions or []
        self.results = results or []

    @property
    def accuracy(self) -> float:
        """Calculate accuracy percentage"""
        if self.questions_answered == 0:
            return 0.0
        return self.current_score / self.questions_answered

    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization"""
        return {
            "version": "1.0",
            "session_id": self.session_id,
            "started_at": self.started_at,
            "last_played_at": self.last_played_at,
            "status": "active",
            "current_score": self.current_score,
            "questions_answered": self.questions_answered,
            "accuracy": self.accuracy,
            "answered_questions": self.answered_questions,
            "results": self.results
        }

    @staticmethod
    def from_dict(data: Dict) -> 'GameSession':
        """Create GameSession from dictionary"""
        return GameSession(
            session_id=data["session_id"],
            started_at=data["started_at"],
            last_played_at=data.get("last_played_at"),
            current_score=data["current_score"],
            questions_answered=data["questions_answered"],
            answered_questions=data.get("answered_questions", []),
            results=data.get("results", [])
        )

    def get_next_question(self, available_pairs: List) -> Optional:
        """
        Get next unanswered question randomly

        Args:
            available_pairs: List of ImagePair objects with annotations

        Returns:
            Random ImagePair that hasn't been answered yet, or None if all done
        """
        # Filter out already answered
        answered_set = set(self.answered_questions)
        unanswered = [pair for pair in available_pairs if pair.pair_id not in answered_set]

        if not unanswered:
            return None  # All questions answered

        # Randomly select from unanswered
        return random.choice(unanswered)

    def record_answer(self, pair_id: str, difficulty: int,
                     click_x: float, click_y: float,
                     correct_roi: Dict,
                     was_correct: bool, distance_from_center: float) -> Dict:
        """
        Record answer and update session

        Args:
            pair_id: ID of the image pair
            difficulty: Difficulty rating (1-5)
            click_x: X coordinate of player's click
            click_y: Y coordinate of player's click
            correct_roi: Dictionary with center_x, center_y, radius
            was_correct: Whether click was inside ROI
            distance_from_center: Distance from click to ROI center

        Returns:
            Result dictionary
        """
        result = {
            "pair_id": pair_id,
            "answered_at": datetime.now().isoformat(),
            "difficulty": difficulty,
            "click_x": click_x,
            "click_y": click_y,
            "correct_roi": correct_roi,
            "was_correct": was_correct,
            "distance_from_center": distance_from_center,
            "points_awarded": 1 if was_correct else 0
        }

        # Update session
        self.answered_questions.append(pair_id)
        self.results.append(result)
        self.current_score += (1 if was_correct else 0)
        self.questions_answered = len(self.answered_questions)
        self.last_played_at = datetime.now().isoformat()

        return result

    def save(self, filepath: str):
        """
        Save session to JSON file

        Args:
            filepath: Path to save JSON file
        """
        # Ensure directory exists
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)

        # Write JSON
        with open(filepath, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)

    @staticmethod
    def load(filepath: str) -> 'GameSession':
        """
        Load session from JSON file

        Args:
            filepath: Path to JSON file

        Returns:
            GameSession object
        """
        with open(filepath, 'r') as f:
            data = json.load(f)
        return GameSession.from_dict(data)

    def __str__(self) -> str:
        return f"GameSession(id={self.session_id}, score={self.current_score}/{self.questions_answered}, accuracy={self.accuracy:.1%})"
