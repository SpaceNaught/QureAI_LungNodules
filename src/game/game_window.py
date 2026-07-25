"""Main game window for nodule identification practice"""

import os
import logging
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QStackedWidget)
from PyQt5.QtCore import Qt, pyqtSignal

from .game_viewer import GameImageViewer
from .result_display import ResultDisplay
from .score_tracker import ScoreTracker
from ..core.data_manager import DataManager
from ..core.image_loader import get_image_loader
from ..core.progress_manager import ProgressManager
from ..utils import message_box

logger = logging.getLogger(__name__)


class GameWindow(QWidget):
    """Window for playing the nodule identification game"""

    back_clicked = pyqtSignal()  # Signal emitted when back button is clicked

    def __init__(self, data_dir: str):
        super().__init__()
        self.data_dir = data_dir
        self.data_manager = DataManager(data_dir)
        self.image_loader = get_image_loader()
        self.progress_manager = ProgressManager(os.path.join(data_dir, "progress", "sessions"))
        self.score_tracker = ScoreTracker()

        self.current_pair = None
        self.current_annotation = None
        self.current_xr_pixmap = None
        self.current_ct_pixmap = None

        self.init_ui()
        self.setWindowTitle("Lung Nodule Identification Game")
        self.resize(800, 1000)  # Taller for 3:4 aspect ratio images

        # Load dataset and start
        self.start_game()

    def init_ui(self):
        """Initialize UI components"""
        from PyQt5.QtGui import QFont

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Stacked widget to switch between question and result views
        self.stacked_widget = QStackedWidget()

        # Question view
        question_widget = QWidget()
        question_layout = QVBoxLayout()
        question_layout.setContentsMargins(0, 0, 0, 0)
        question_layout.setSpacing(0)

        # Top progress section
        progress_section = QWidget()
        progress_layout = QVBoxLayout()
        progress_layout.setContentsMargins(16, 12, 16, 12)
        progress_layout.setSpacing(12)

        # Top bar with back button
        top_bar_row = QWidget()
        top_bar_layout = QHBoxLayout()
        top_bar_layout.setContentsMargins(0, 0, 0, 0)
        top_bar_layout.setSpacing(0)

        # Back button
        back_btn = QPushButton("←")
        back_btn.setFixedSize(40, 40)
        back_btn.clicked.connect(self.on_back_clicked)
        back_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                color: #9ca3af;
                font-size: 20px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.1);
                border-radius: 20px;
            }
        """)

        top_bar_layout.addWidget(back_btn)
        top_bar_layout.addStretch()
        top_bar_row.setLayout(top_bar_layout)
        top_bar_row.setStyleSheet("background: transparent; border: none;")

        progress_layout.addWidget(top_bar_row)

        # Score tracker
        self.score_tracker.setStyleSheet("background: transparent; border: none;")
        progress_layout.addWidget(self.score_tracker)

        # Case info row
        info_row = QWidget()
        info_layout = QHBoxLayout()
        info_layout.setContentsMargins(0, 0, 0, 0)

        self.case_label = QLabel("Case 1")
        case_font = QFont("Manrope", 12)
        self.case_label.setFont(case_font)
        self.case_label.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        self.progress_fraction = QLabel("1/10")
        progress_font = QFont("Manrope", 12)
        self.progress_fraction.setFont(progress_font)
        self.progress_fraction.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        info_layout.addWidget(self.case_label)
        info_layout.addStretch()
        info_layout.addWidget(self.progress_fraction)
        info_row.setLayout(info_layout)
        info_row.setStyleSheet("background: transparent; border: none;")

        # Progress bar
        progress_bar_container = QWidget()
        progress_bar_container.setFixedHeight(8)
        progress_bar_container.setStyleSheet("""
            QWidget {
                background-color: rgba(107, 114, 128, 0.2);
                border-radius: 4px;
                border: none;
            }
        """)

        self.progress_bar = QWidget(progress_bar_container)
        self.progress_bar.setStyleSheet("""
            QWidget {
                background-color: #135bec;
                border-radius: 4px;
                border: none;
            }
        """)
        self.progress_bar.setGeometry(0, 0, 0, 8)  # Will update width dynamically

        progress_layout.addWidget(info_row)
        progress_layout.addWidget(progress_bar_container)
        progress_section.setLayout(progress_layout)
        progress_section.setStyleSheet("background-color: #101622; border: none;")

        # Main content area - centered image viewer
        content_widget = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(16, 16, 16, 16)
        content_layout.setSpacing(0)

        self.game_viewer = GameImageViewer()
        self.game_viewer.click_registered.connect(self.on_click_registered)

        # Add viewer with stretch to take all available space
        # Note: GameImageViewer handles centering internally, so no alignment needed
        content_layout.addWidget(self.game_viewer, 1)
        content_widget.setLayout(content_layout)
        content_widget.setStyleSheet("background-color: #101622; border: none;")

        # Bottom button section
        bottom_section = QWidget()
        bottom_layout = QVBoxLayout()
        bottom_layout.setContentsMargins(16, 12, 16, 16)

        self.submit_btn = QPushButton("Finalize Selection")
        submit_font = QFont("Manrope", 14, QFont.Bold)
        self.submit_btn.setFont(submit_font)
        self.submit_btn.clicked.connect(self.submit_answer)
        self.submit_btn.setEnabled(False)
        self.submit_btn.setMinimumHeight(48)
        self.submit_btn.setStyleSheet("""
            QPushButton {
                background-color: #135bec;
                color: #ffffff;
                border: none;
                border-radius: 8px;
                padding: 12px 20px;
            }
            QPushButton:hover {
                background-color: #0d47b8;
            }
            QPushButton:pressed {
                background-color: #0a3a9a;
            }
            QPushButton:disabled {
                background-color: #3f3f46;
                color: #71717a;
            }
        """)

        bottom_layout.addWidget(self.submit_btn)
        bottom_section.setLayout(bottom_layout)
        bottom_section.setStyleSheet("background-color: #101622; border: none;")

        question_layout.addWidget(progress_section)
        question_layout.addWidget(content_widget, 1)  # Take remaining space
        question_layout.addWidget(bottom_section)
        question_widget.setLayout(question_layout)
        question_widget.setStyleSheet("background-color: #101622; border: none;")

        # Result view
        self.result_display = ResultDisplay()
        self.result_display.next_question.connect(self.next_question)

        self.stacked_widget.addWidget(question_widget)  # Index 0
        self.stacked_widget.addWidget(self.result_display)  # Index 1

        # Add to main layout
        main_layout.addWidget(self.stacked_widget)

        self.setLayout(main_layout)

        # Overall window style
        self.setStyleSheet("""
            QWidget {
                background-color: #101622;
                font-family: 'Manrope', sans-serif;
            }
        """)

        # Store progress bar container for width calculations
        self.progress_bar_container = progress_bar_container

    def start_game(self):
        """Start or resume game session"""
        try:
            # Load dataset index
            self.data_manager.load_dataset_index()

            # Get annotated pairs only
            annotated_pairs = self.data_manager.get_annotated_pairs()

            if not annotated_pairs:
                message_box.warning(
                    self,
                    "No Annotations",
                    "No annotated images found. Please label some images first in Labeling Mode."
                )
                self.close()
                return

            # Create new session
            self.progress_manager.create_new_session()

            logger.info(f"Started game with {len(annotated_pairs)} annotated pairs")

            # Load first question
            self.load_next_question()

        except Exception as e:
            logger.error(f"Error starting game: {e}")
            message_box.critical(self, "Error", f"Failed to start game:\n{e}")
            self.close()

    def load_next_question(self):
        """Load next question"""
        # Get next unanswered question
        annotated_pairs = self.data_manager.get_annotated_pairs()
        next_pair = self.progress_manager.get_next_question(annotated_pairs)

        if not next_pair:
            # Game complete!
            self.show_completion()
            return

        self.current_pair = next_pair

        # Load annotation
        self.current_annotation = self.data_manager.load_annotation(next_pair.pair_id)

        if not self.current_annotation:
            logger.error(f"Failed to load annotation for pair {next_pair.pair_id}")
            self.load_next_question()  # Skip to next
            return

        # Load images
        self.current_xr_pixmap = self.image_loader.load_image(next_pair.xr_path)
        self.current_ct_pixmap = self.image_loader.load_image(next_pair.ct_path)

        if not self.current_xr_pixmap or not self.current_ct_pixmap:
            logger.error(f"Failed to load images for pair {next_pair.pair_id}")
            self.load_next_question()  # Skip to next
            return

        # Display XR (not CT yet)
        self.game_viewer.set_image(self.current_xr_pixmap)
        self.game_viewer.enable_clicking(True)

        # Reset submit button
        self.submit_btn.setEnabled(False)

        # Show question view
        self.stacked_widget.setCurrentIndex(0)

        # Update progress display
        self.update_progress()

    def update_progress(self):
        """Update progress display"""
        session = self.progress_manager.current_session
        total_questions = len(self.data_manager.get_annotated_pairs())
        current_question = session.questions_answered + 1

        # Update labels
        self.case_label.setText(f"Case {current_question}")
        self.progress_fraction.setText(f"{current_question}/{total_questions}")

        # Update progress bar width
        if total_questions > 0:
            progress_percent = (current_question / total_questions)
            bar_width = int(self.progress_bar_container.width() * progress_percent)
            self.progress_bar.setGeometry(0, 0, bar_width, 8)

    def on_click_registered(self, x: float, y: float):
        """Handle click on image"""
        self.submit_btn.setEnabled(True)
        logger.debug(f"Click registered at ({x:.1f}, {y:.1f})")

    def submit_answer(self):
        """Submit current answer"""
        click_pos = self.game_viewer.get_click_position()

        if not click_pos or not self.current_annotation:
            return

        # Disable further clicking
        self.game_viewer.enable_clicking(False)
        self.submit_btn.setEnabled(False)

        # Record answer
        result = self.progress_manager.record_answer(
            self.current_pair,
            self.current_annotation,
            click_pos[0],
            click_pos[1]
        )

        # Show result
        self.show_result(result)

    def show_result(self, result: dict):
        """Show result display"""
        self.result_display.show_result(
            xr_pixmap=self.current_xr_pixmap,
            ct_pixmap=self.current_ct_pixmap,
            correct_roi=result['correct_roi'],
            click_pos=(result['click_x'], result['click_y']),
            was_correct=result['was_correct'],
            difficulty=result['difficulty'],
            distance=result['distance_from_center']
        )

        # Update score
        session = self.progress_manager.current_session
        self.score_tracker.update_score(session.current_score, session.questions_answered)

        # Switch to result view
        self.stacked_widget.setCurrentIndex(1)

    def next_question(self):
        """Move to next question"""
        self.game_viewer.clear_click()
        self.load_next_question()

    def show_completion(self):
        """Show game completion message"""
        session = self.progress_manager.current_session

        message_box.information(
            self,
            "Game Complete!",
            f"Congratulations! You've completed all questions.\n\n"
            f"Final Score: {session.current_score} / {session.questions_answered}\n"
            f"Accuracy: {session.accuracy:.1%}"
        )

        self.close()

    def on_back_clicked(self):
        """Handle back button click"""
        logger.info("Back button clicked in game window")
        self.back_clicked.emit()

    def closeEvent(self, event):
        """Handle window close"""
        # Session is auto-saved after each answer
        event.accept()
