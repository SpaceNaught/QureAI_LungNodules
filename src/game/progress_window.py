"""Progress and history window for game statistics"""

import os
import glob
import logging
from datetime import datetime
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QScrollArea, QStackedWidget, QButtonGroup)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

from .stats_card_widget import StatsCardWidget
from .circular_progress import CircularProgressWidget
from ..models.game_session import GameSession

logger = logging.getLogger(__name__)


class ProgressWindow(QWidget):
    """Window for displaying game progress and history"""

    back_clicked = pyqtSignal()

    def __init__(self, data_dir: str):
        super().__init__()
        self.data_dir = data_dir
        self.sessions_dir = os.path.join(data_dir, "progress", "sessions")
        self.current_tab = "history"

        # Data storage
        self.all_sessions = []
        self.history_items = []
        self.total_score = 0
        self.total_questions = 0
        self.overall_accuracy = 0.0

        self.init_ui()
        self.setWindowTitle("Your Progress")
        self.resize(800, 900)

    def init_ui(self):
        """Initialize UI components"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Top App Bar
        top_bar = self.create_top_bar()
        main_layout.addWidget(top_bar)

        # Main content area
        content_widget = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(16, 16, 16, 16)
        content_layout.setSpacing(16)

        # Stats cards section
        stats_section = self.create_stats_section()
        content_layout.addWidget(stats_section)

        # Tab buttons
        tab_buttons = self.create_tab_buttons()
        content_layout.addWidget(tab_buttons)

        # Stacked widget for History/Stats views
        self.views_stack = QStackedWidget()

        # History view
        self.history_view = self.create_history_view()
        self.views_stack.addWidget(self.history_view)

        # Stats view
        self.stats_view = self.create_stats_view()
        self.views_stack.addWidget(self.stats_view)

        content_layout.addWidget(self.views_stack, 1)

        content_widget.setLayout(content_layout)
        content_widget.setStyleSheet("background-color: #101622;")

        main_layout.addWidget(content_widget, 1)

        self.setLayout(main_layout)

        # Overall window style
        self.setStyleSheet("""
            QWidget {
                background-color: #101622;
                font-family: 'Manrope', sans-serif;
            }
        """)

    def create_top_bar(self):
        """Create top app bar with back button"""
        top_bar = QWidget()
        top_bar_layout = QHBoxLayout()
        top_bar_layout.setContentsMargins(16, 16, 16, 12)

        # Back button
        back_btn = QPushButton("←")
        back_btn.setFixedSize(48, 48)
        back_btn.clicked.connect(self.on_back_clicked)
        back_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                color: #ffffff;
                font-size: 24px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.1);
                border-radius: 24px;
            }
        """)

        # Title
        title = QLabel("Your Progress")
        title.setAlignment(Qt.AlignCenter)
        title_font = QFont("Manrope", 18, QFont.Bold)
        title.setFont(title_font)
        title.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        # Spacer
        spacer = QWidget()
        spacer.setFixedSize(48, 48)

        top_bar_layout.addWidget(back_btn)
        top_bar_layout.addStretch()
        top_bar_layout.addWidget(title)
        top_bar_layout.addStretch()
        top_bar_layout.addWidget(spacer)

        top_bar.setLayout(top_bar_layout)
        top_bar.setStyleSheet("background-color: #101622;")

        return top_bar

    def create_stats_section(self):
        """Create stats cards section"""
        stats_container = QWidget()
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(12)
        stats_layout.setContentsMargins(0, 0, 0, 0)

        # Card 1: Total Score
        self.score_card = StatsCardWidget(
            title="Total Score",
            value="0/0",
            subtitle="Correct"
        )

        # Card 2: Cases Reviewed
        self.cases_card = StatsCardWidget(
            title="Cases",
            value="0",
            subtitle="Reviewed"
        )

        # Card 3: Circular progress (accuracy)
        accuracy_container = QWidget()
        accuracy_layout = QVBoxLayout()
        accuracy_layout.setContentsMargins(16, 16, 16, 16)
        accuracy_layout.setAlignment(Qt.AlignCenter)

        self.circular_progress = CircularProgressWidget(0.0)

        accuracy_layout.addWidget(self.circular_progress)
        accuracy_container.setLayout(accuracy_layout)
        accuracy_container.setStyleSheet("""
            QWidget {
                background-color: rgba(255, 255, 255, 0.05);
                border-radius: 12px;
                border: none;
            }
        """)

        stats_layout.addWidget(self.score_card, 1)
        stats_layout.addWidget(self.cases_card, 1)
        stats_layout.addWidget(accuracy_container, 1)

        stats_container.setLayout(stats_layout)
        stats_container.setStyleSheet("background: transparent;")

        return stats_container

    def create_tab_buttons(self):
        """Create segmented tab buttons"""
        tab_container = QWidget()
        tab_layout = QHBoxLayout()
        tab_layout.setSpacing(0)
        tab_layout.setContentsMargins(0, 0, 0, 0)

        # Button group for mutual exclusivity
        self.tab_group = QButtonGroup()

        # History button
        self.history_btn = QPushButton("History")
        self.history_btn.setCheckable(True)
        self.history_btn.setChecked(True)
        self.history_btn.clicked.connect(lambda: self.switch_tab("history"))
        self.tab_group.addButton(self.history_btn)

        # Stats button
        self.stats_btn = QPushButton("Stats")
        self.stats_btn.setCheckable(True)
        self.stats_btn.clicked.connect(lambda: self.switch_tab("stats"))
        self.tab_group.addButton(self.stats_btn)

        # Styling
        button_font = QFont("Manrope", 13, QFont.Medium)
        for btn in [self.history_btn, self.stats_btn]:
            btn.setFont(button_font)
            btn.setMinimumHeight(40)
            btn.setCursor(Qt.PointingHandCursor)

        tab_layout.addWidget(self.history_btn)
        tab_layout.addWidget(self.stats_btn)

        tab_container.setLayout(tab_layout)
        tab_container.setStyleSheet("""
            QPushButton {
                background-color: #1a2130;
                color: #9ca3af;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                margin: 2px;
            }
            QPushButton:checked {
                background-color: #135bec;
                color: #ffffff;
            }
            QPushButton:hover:!checked {
                background-color: #2a3140;
            }
        """)

        return tab_container

    def create_history_view(self):
        """Create history list view"""
        history_widget = QWidget()
        history_layout = QVBoxLayout()
        history_layout.setContentsMargins(0, 0, 0, 0)
        history_layout.setSpacing(8)

        # Scroll area for history items
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                background: transparent;
                width: 8px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background: rgba(255, 255, 255, 0.2);
                border-radius: 4px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: rgba(255, 255, 255, 0.3);
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

        # Container for history items
        self.history_container = QWidget()
        self.history_items_layout = QVBoxLayout()
        self.history_items_layout.setSpacing(12)
        self.history_items_layout.setContentsMargins(0, 0, 0, 0)
        self.history_items_layout.setAlignment(Qt.AlignTop)
        self.history_container.setLayout(self.history_items_layout)
        self.history_container.setStyleSheet("background: transparent;")

        scroll_area.setWidget(self.history_container)

        history_layout.addWidget(scroll_area)
        history_widget.setLayout(history_layout)
        history_widget.setStyleSheet("background: transparent;")

        return history_widget

    def create_stats_view(self):
        """Create stats summary view"""
        stats_widget = QWidget()
        stats_layout = QVBoxLayout()
        stats_layout.setSpacing(16)
        stats_layout.setContentsMargins(0, 0, 0, 0)
        stats_layout.setAlignment(Qt.AlignTop)

        # Title
        title = QLabel("Summary Statistics")
        title_font = QFont("Manrope", 18, QFont.Bold)
        title.setFont(title_font)
        title.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        # Stats list
        self.stats_summary_label = QLabel()
        summary_font = QFont("Manrope", 14)
        self.stats_summary_label.setFont(summary_font)
        self.stats_summary_label.setWordWrap(True)
        self.stats_summary_label.setStyleSheet("color: #e5e7eb; background: transparent; border: none; padding: 16px;")

        stats_layout.addWidget(title)
        stats_layout.addWidget(self.stats_summary_label)
        stats_layout.addStretch()

        stats_widget.setLayout(stats_layout)
        stats_widget.setStyleSheet("background: transparent;")

        return stats_widget

    def switch_tab(self, tab_name: str):
        """Switch between History and Stats tabs"""
        self.current_tab = tab_name
        if tab_name == "history":
            self.views_stack.setCurrentIndex(0)
        else:
            self.views_stack.setCurrentIndex(1)

    def load_session_data(self):
        """Load all session data from JSON files"""
        logger.info(f"Loading session data from {self.sessions_dir}")

        # Find all session files
        pattern = os.path.join(self.sessions_dir, "session_*.json")
        session_files = glob.glob(pattern)

        logger.info(f"Found {len(session_files)} session files")

        # Load each session
        self.all_sessions = []
        for filepath in session_files:
            try:
                session = GameSession.load(filepath)
                self.all_sessions.append(session)
            except Exception as e:
                logger.error(f"Failed to load session {filepath}: {e}")

        # Calculate aggregate stats
        self.calculate_stats()
        self.prepare_history()

        # Update UI
        self.update_stats_display()
        self.populate_history_view()
        self.update_stats_summary()

    def calculate_stats(self):
        """Calculate aggregate statistics"""
        if not self.all_sessions:
            self.total_score = 0
            self.total_questions = 0
            self.overall_accuracy = 0.0
            logger.info("No sessions found")
            return

        self.total_score = sum(s.current_score for s in self.all_sessions)
        self.total_questions = sum(s.questions_answered for s in self.all_sessions)
        self.overall_accuracy = (
            self.total_score / self.total_questions
            if self.total_questions > 0 else 0.0
        )

        logger.info(f"Stats: {self.total_score}/{self.total_questions} = {self.overall_accuracy:.1%}")

    def prepare_history(self):
        """Prepare history items sorted by date"""
        self.history_items = []

        for session in self.all_sessions:
            for result in session.results:
                # Store full result data for review
                item = {
                    'pair_id': result['pair_id'],
                    'answered_at': result['answered_at'],
                    'was_correct': result['was_correct'],
                    'difficulty': result['difficulty'],
                    'session_id': session.session_id,
                    # Additional data for case review
                    'click_x': result.get('click_x', 0),
                    'click_y': result.get('click_y', 0),
                    'correct_roi': result.get('correct_roi', {}),
                    'distance_from_center': result.get('distance_from_center', 0)
                }
                self.history_items.append(item)

        # Sort by date descending (most recent first)
        self.history_items.sort(
            key=lambda x: x['answered_at'],
            reverse=True
        )

        logger.info(f"Prepared {len(self.history_items)} history items")

    def update_stats_display(self):
        """Update stats cards with current data"""
        self.score_card.set_value(f"{self.total_score}/{self.total_questions}")
        self.cases_card.set_value(str(self.total_questions))
        self.circular_progress.set_percentage(self.overall_accuracy)

    def populate_history_view(self):
        """Populate the history view with items"""
        # Clear existing items
        while self.history_items_layout.count():
            child = self.history_items_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        if not self.history_items:
            # Show empty state
            empty_label = QLabel("No history yet\n\nYour reviewed cases will appear here.\nStart playing to track your progress!")
            empty_label.setAlignment(Qt.AlignCenter)
            empty_label.setWordWrap(True)
            empty_font = QFont("Manrope", 14)
            empty_label.setFont(empty_font)
            empty_label.setStyleSheet("""
                QLabel {
                    color: #9ca3af;
                    background: transparent;
                    border: none;
                    padding: 40px;
                }
            """)
            self.history_items_layout.addWidget(empty_label)
            return

        # Add history items
        for item in self.history_items:
            history_card = self.create_history_item(item)
            self.history_items_layout.addWidget(history_card)

    def create_history_item(self, item: dict):
        """Create a single history item card"""
        card = QWidget()
        card.setCursor(Qt.PointingHandCursor)

        # Make card clickable
        def on_click(event):
            self.open_case_review(item)
        card.mousePressEvent = on_click

        card_layout = QHBoxLayout()
        card_layout.setSpacing(12)
        card_layout.setContentsMargins(16, 12, 16, 12)

        # Icon
        icon_label = QLabel("📋")
        icon_font = QFont("Segoe UI Emoji", 20)
        icon_label.setFont(icon_font)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setFixedSize(40, 40)
        icon_label.setStyleSheet("""
            QLabel {
                background-color: rgba(19, 91, 236, 0.2);
                border-radius: 8px;
                border: none;
            }
        """)

        # Info section
        info_widget = QWidget()
        info_layout = QVBoxLayout()
        info_layout.setSpacing(2)
        info_layout.setContentsMargins(0, 0, 0, 0)

        # Case number
        case_label = QLabel(f"Case #{item['pair_id']}")
        case_font = QFont("Manrope", 13, QFont.DemiBold)
        case_label.setFont(case_font)
        case_label.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        # Date
        try:
            dt = datetime.fromisoformat(item['answered_at'])
            date_str = dt.strftime("%B %d, %Y")
        except:
            date_str = "Unknown date"

        date_label = QLabel(date_str)
        date_font = QFont("Manrope", 11)
        date_label.setFont(date_font)
        date_label.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        info_layout.addWidget(case_label)
        info_layout.addWidget(date_label)
        info_widget.setLayout(info_layout)
        info_widget.setStyleSheet("background: transparent;")

        # Result badge
        result_widget = QWidget()
        result_layout = QHBoxLayout()
        result_layout.setSpacing(8)
        result_layout.setContentsMargins(0, 0, 0, 0)

        if item['was_correct']:
            result_text = "Correct"
            result_color = "#10b981"
            result_bg = "rgba(16, 185, 129, 0.2)"
            badge_symbol = "✓"
        else:
            result_text = "Incorrect"
            result_color = "#ef4444"
            result_bg = "rgba(239, 68, 68, 0.2)"
            badge_symbol = "✗"

        result_label = QLabel(result_text)
        result_label_font = QFont("Manrope", 12, QFont.Medium)
        result_label.setFont(result_label_font)
        result_label.setStyleSheet(f"color: {result_color}; background: transparent; border: none;")

        badge = QLabel(badge_symbol)
        badge.setFixedSize(24, 24)
        badge.setAlignment(Qt.AlignCenter)
        badge_font = QFont("Manrope", 14, QFont.Bold)
        badge.setFont(badge_font)
        badge.setStyleSheet(f"""
            QLabel {{
                background-color: {result_bg};
                color: {result_color};
                border-radius: 12px;
                border: none;
            }}
        """)

        result_layout.addWidget(result_label)
        result_layout.addWidget(badge)
        result_widget.setLayout(result_layout)
        result_widget.setStyleSheet("background: transparent;")

        # Add all to card layout
        card_layout.addWidget(icon_label)
        card_layout.addWidget(info_widget, 1)
        card_layout.addWidget(result_widget)

        card.setLayout(card_layout)
        card.setStyleSheet("""
            QWidget {
                background-color: #1a2130;
                border-radius: 12px;
                border: none;
            }
            QWidget:hover {
                background-color: #242d3f;
            }
        """)

        return card

    def open_case_review(self, item: dict):
        """Open case review dialog for a history item"""
        from .case_review_dialog import CaseReviewDialog

        logger.info(f"Opening case review for {item['pair_id']}")

        try:
            dialog = CaseReviewDialog(item, self.data_dir, self)
            dialog.exec_()
        except Exception as e:
            logger.error(f"Error opening case review: {e}", exc_info=True)
            from ..utils import message_box
            message_box.styled_message_box(
                self,
                message_box.QMessageBox.Critical,
                "Error",
                f"Failed to open case review: {e}"
            )

    def update_stats_summary(self):
        """Update the stats summary text"""
        if not self.all_sessions:
            summary = "No data available yet.\n\nStart playing to see your statistics!"
        else:
            total_sessions = len(self.all_sessions)
            avg_score_per_session = (
                self.total_score / total_sessions
                if total_sessions > 0 else 0
            )

            # Calculate best session
            best_session = max(self.all_sessions, key=lambda s: s.accuracy if s.questions_answered > 0 else 0)
            best_accuracy = best_session.accuracy if best_session.questions_answered > 0 else 0

            summary = f"""Total Sessions: {total_sessions}
Total Questions Answered: {self.total_questions}
Correct Answers: {self.total_score}
Overall Accuracy: {self.overall_accuracy:.1%}
Average Score per Session: {avg_score_per_session:.1f}
Best Session Accuracy: {best_accuracy:.1%}"""

        self.stats_summary_label.setText(summary)

    def on_back_clicked(self):
        """Handle back button click"""
        logger.info("Back button clicked in progress window")
        self.back_clicked.emit()
