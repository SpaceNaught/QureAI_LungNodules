"""Game progress and session management"""

import logging
import os
from typing import List, Optional

from ..models.game_session import GameSession
from ..models.image_pair import ImagePair
from ..models.annotation import Annotation
from ..utils.geometry import distance

logger = logging.getLogger(__name__)


class ProgressManager:
    """Manages game sessions and progress"""

    def __init__(self, sessions_dir: str):
        """
        Initialize progress manager

        Args:
            sessions_dir: Directory for storing session files
        """
        self.sessions_dir = sessions_dir
        os.makedirs(sessions_dir, exist_ok=True)

        self.current_session: Optional[GameSession] = None

    def create_new_session(self) -> GameSession:
        """
        Create a new game session

        Returns:
            New GameSession object
        """
        session = GameSession()
        self.current_session = session
        logger.info(f"Created new session: {session.session_id}")
        return session

    def load_session(self, session_id: str) -> Optional[GameSession]:
        """
        Load existing session

        Args:
            session_id: Session identifier

        Returns:
            GameSession object or None if not found
        """
        session_path = os.path.join(self.sessions_dir, f"{session_id}.json")

        try:
            session = GameSession.load(session_path)
            self.current_session = session
            logger.info(f"Loaded session: {session_id}")
            return session
        except Exception as e:
            logger.error(f"Error loading session {session_id}: {e}")
            return None

    def save_current_session(self):
        """Save current session to file"""
        if not self.current_session:
            return

        session_path = os.path.join(self.sessions_dir, f"{self.current_session.session_id}.json")

        try:
            self.current_session.save(session_path)
            logger.debug(f"Saved session: {self.current_session.session_id}")
        except Exception as e:
            logger.error(f"Error saving session: {e}")
            raise

    def get_next_question(self, available_pairs: List[ImagePair]) -> Optional[ImagePair]:
        """
        Get next unanswered question

        Args:
            available_pairs: List of annotated ImagePair objects

        Returns:
            Random unanswered ImagePair or None if all done
        """
        if not self.current_session:
            return None

        return self.current_session.get_next_question(available_pairs)

    def record_answer(self, pair: ImagePair, annotation: Annotation,
                     click_x: float, click_y: float) -> dict:
        """
        Record answer for a question

        Args:
            pair: ImagePair for this question
            annotation: Annotation with correct ROI
            click_x: X coordinate of player's click (in image pixels)
            click_y: Y coordinate of player's click (in image pixels)

        Returns:
            Result dictionary with answer details
        """
        if not self.current_session:
            raise ValueError("No active session")

        roi = annotation.roi

        # Check if click is inside ROI
        is_correct = roi.contains_point(click_x, click_y)

        # Calculate distance from center
        dist = distance(click_x, click_y, roi.center_x, roi.center_y)

        # Record in session
        result = self.current_session.record_answer(
            pair_id=pair.pair_id,
            difficulty=annotation.difficulty,
            click_x=click_x,
            click_y=click_y,
            correct_roi=roi.to_dict(),
            was_correct=is_correct,
            distance_from_center=dist
        )

        # Save session
        self.save_current_session()

        logger.info(f"Recorded answer for {pair.pair_id}: {'correct' if is_correct else 'incorrect'}")

        return result
