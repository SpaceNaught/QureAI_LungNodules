"""Main application window with mode selection"""

import os
import logging
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QSpacerItem, QSizePolicy)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

logger = logging.getLogger(__name__)


class MainWindow(QWidget):
    """Main window for mode selection"""

    # Signals for requesting mode changes
    labeling_mode_requested = pyqtSignal()
    game_mode_requested = pyqtSignal()
    progress_requested = pyqtSignal()

    def __init__(self, data_dir: str):
        super().__init__()
        self.data_dir = data_dir

        self.init_ui()
        self.setWindowTitle("NodulePro - Select Your Mode")
        self.resize(800, 900)

    def init_ui(self):
        """Initialize UI components"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Top bar with title
        top_bar = QWidget()
        top_bar_layout = QVBoxLayout()
        top_bar_layout.setContentsMargins(16, 24, 16, 24)

        title = QLabel("Select Your Mode")
        title.setAlignment(Qt.AlignCenter)
        title_font = QFont("Manrope", 20, QFont.Bold)
        title.setFont(title_font)
        title.setStyleSheet("""
            QLabel {
                color: #ffffff;
                padding: 8px;
            }
        """)
        top_bar_layout.addWidget(title)
        top_bar.setLayout(top_bar_layout)
        main_layout.addWidget(top_bar)

        # Main content area with vertical centering
        content_widget = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(0, 0, 0, 0)

        # Top spacer to center content vertically
        content_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # Cards container
        cards_container = QWidget()
        cards_layout = QVBoxLayout()
        cards_layout.setSpacing(20)
        cards_layout.setContentsMargins(60, 0, 60, 0)

        # Card 1: Labeling Data
        labeling_card = self.create_mode_card(
            icon="📝",
            title="Labeling Data",
            description="Review and annotate scans to build your expertise.",
            callback=self.open_labeling_mode
        )
        cards_layout.addWidget(labeling_card)

        # Card 2: Playing Game
        game_card = self.create_mode_card(
            icon="🎮",
            title="Playing Game",
            description="Test your skills identifying nodules in real-time scenarios.",
            callback=self.open_game_mode
        )
        cards_layout.addWidget(game_card)

        # Card 3: View Progress
        progress_card = self.create_mode_card(
            icon="📊",
            title="View Progress",
            description="Review your game statistics and practice history.",
            callback=self.open_progress
        )
        cards_layout.addWidget(progress_card)

        cards_container.setLayout(cards_layout)
        content_layout.addWidget(cards_container)

        # Bottom spacer
        content_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        content_widget.setLayout(content_layout)
        main_layout.addWidget(content_widget)

        self.setLayout(main_layout)

        # Set dark theme
        self.setStyleSheet("""
            QWidget {
                background-color: #101622;
                font-family: 'Manrope', sans-serif;
            }
        """)

    def create_mode_card(self, icon: str, title: str, description: str, callback):
        """Create a mode selection card"""
        # Use a QWidget container instead of QPushButton to avoid text rendering issues
        card_container = QWidget()
        card_container.setCursor(Qt.PointingHandCursor)

        # Make it clickable
        card_container.mousePressEvent = lambda event: callback()

        # Card layout - vertical with icon on top
        card_layout = QVBoxLayout()
        card_layout.setSpacing(16)
        card_layout.setContentsMargins(32, 32, 32, 32)
        card_layout.setAlignment(Qt.AlignTop | Qt.AlignLeft)

        # Icon container
        icon_label = QLabel(icon)
        icon_label.setAlignment(Qt.AlignLeft)
        icon_label.setFixedSize(56, 56)
        icon_font = QFont("Segoe UI Emoji", 28)
        icon_label.setFont(icon_font)
        icon_label.setStyleSheet("""
            QLabel {
                background-color: rgba(19, 91, 236, 0.15);
                border-radius: 10px;
                border: none;
                color: #135bec;
            }
        """)

        # Text container
        text_widget = QWidget()
        text_layout = QVBoxLayout()
        text_layout.setSpacing(8)
        text_layout.setContentsMargins(0, 0, 0, 0)

        title_label = QLabel(title)
        title_font = QFont("Manrope", 20, QFont.Bold)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        desc_label = QLabel(description)
        desc_font = QFont("Manrope", 15)
        desc_label.setFont(desc_font)
        desc_label.setWordWrap(True)
        desc_label.setMinimumHeight(60)
        desc_label.setStyleSheet("color: #94a3b8; background: transparent; border: none;")

        text_layout.addWidget(title_label)
        text_layout.addWidget(desc_label)
        text_widget.setLayout(text_layout)
        text_widget.setStyleSheet("background: transparent;")

        card_layout.addWidget(icon_label)
        card_layout.addWidget(text_widget)

        card_container.setLayout(card_layout)

        # Style the card
        card_container.setStyleSheet("""
            QWidget {
                background-color: rgba(255, 255, 255, 0.05);
                border: none;
                border-radius: 12px;
            }
            QWidget:hover {
                background-color: rgba(19, 91, 236, 0.1);
                border: none;
            }
        """)

        return card_container

    def open_labeling_mode(self):
        """Request to open labeling mode"""
        logger.info("Labeling mode requested")
        self.labeling_mode_requested.emit()

    def open_game_mode(self):
        """Request to open game mode"""
        logger.info("Game mode requested")
        self.game_mode_requested.emit()

    def open_progress(self):
        """Request to open progress window"""
        logger.info("Progress requested")
        self.progress_requested.emit()
