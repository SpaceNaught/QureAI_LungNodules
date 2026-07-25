"""Score tracker widget for displaying game progress"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout
from PyQt5.QtCore import Qt


class ScoreTracker(QWidget):
    """Widget to display current score and statistics"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_score = 0
        self.total_questions = 0
        self.init_ui()

    def init_ui(self):
        """Initialize UI components"""
        from PyQt5.QtGui import QFont

        layout = QHBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)

        # Score label
        self.score_label = QLabel("Score: 0 / 0")
        score_font = QFont("Manrope", 14, QFont.Bold)
        self.score_label.setFont(score_font)
        self.score_label.setStyleSheet("""
            color: #10b981;
            background: transparent;
            border: none;
        """)

        # Accuracy label
        self.accuracy_label = QLabel("Accuracy: 0%")
        accuracy_font = QFont("Manrope", 14)
        self.accuracy_label.setFont(accuracy_font)
        self.accuracy_label.setStyleSheet("""
            color: #60a5fa;
            background: transparent;
            border: none;
        """)

        layout.addWidget(self.score_label)
        layout.addSpacing(20)
        layout.addWidget(self.accuracy_label)
        layout.addStretch()

        self.setLayout(layout)
        self.setStyleSheet("background: transparent; border: none;")

    def update_score(self, score: int, total: int):
        """
        Update score display

        Args:
            score: Current score (correct answers)
            total: Total questions answered
        """
        self.current_score = score
        self.total_questions = total

        self.score_label.setText(f"Score: {score} / {total}")

        if total > 0:
            accuracy = (score / total) * 100
            self.accuracy_label.setText(f"Accuracy: {accuracy:.1f}%")
        else:
            self.accuracy_label.setText("Accuracy: 0%")

    def reset(self):
        """Reset score to zero"""
        self.update_score(0, 0)
