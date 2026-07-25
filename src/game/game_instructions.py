"""Game instructions screen"""

import logging
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QSpacerItem, QSizePolicy)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

logger = logging.getLogger(__name__)


class GameInstructions(QWidget):
    """How to Play screen for game mode"""

    start_game = pyqtSignal()  # Signal emitted when Start Game is clicked
    back_clicked = pyqtSignal()  # Signal emitted when back button is clicked

    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setWindowTitle("How to Play - Game")
        self.resize(600, 800)

    def init_ui(self):
        """Initialize UI components"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Top App Bar
        top_bar = QWidget()
        top_bar_layout = QHBoxLayout()
        top_bar_layout.setContentsMargins(16, 16, 16, 12)

        # Back button
        back_btn = QPushButton("←")
        back_btn.setFixedSize(40, 40)
        back_btn.clicked.connect(self.on_back_clicked)
        back_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                color: #ffffff;
                font-size: 20px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.1);
                border-radius: 20px;
            }
        """)

        # Spacers to center (no title in top bar)
        top_bar_layout.addWidget(back_btn)
        top_bar_layout.addStretch()
        spacer = QWidget()
        spacer.setFixedSize(40, 40)
        top_bar_layout.addWidget(spacer)

        top_bar.setLayout(top_bar_layout)
        top_bar.setStyleSheet("background-color: #101622; border: none;")

        # Main content area
        content_widget = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(16, 8, 16, 24)
        content_layout.setSpacing(24)

        # Title
        title = QLabel("How to Play")
        title.setAlignment(Qt.AlignCenter)
        title_font = QFont("Manrope", 32, QFont.ExtraBold)
        title.setFont(title_font)
        title.setStyleSheet("color: #ffffff; background: transparent; border: none; padding: 8px 0;")

        content_layout.addWidget(title)

        # Instruction cards container
        cards_container = QWidget()
        cards_layout = QVBoxLayout()
        cards_layout.setSpacing(16)

        # Card 1: Examine the Scan
        card1 = self.create_instruction_card(
            icon="📋",
            title="Examine the Scan",
            description="Carefully review the provided chest X-ray or CT scan."
        )
        cards_layout.addWidget(card1)

        # Card 2: Identify the Nodule
        card2 = self.create_instruction_card(
            icon="🎯",
            title="Identify the Nodule",
            description="Tap directly on the location of the suspected nodule."
        )
        cards_layout.addWidget(card2)

        # Card 3: Be Accurate
        card3 = self.create_instruction_card(
            icon="✓",
            title="Be Accurate",
            description="Your score is based only on precision."
        )
        cards_layout.addWidget(card3)

        cards_container.setLayout(cards_layout)
        cards_container.setStyleSheet("background: transparent; border: none;")

        content_layout.addWidget(cards_container)

        # Flexible spacer to push button to bottom
        content_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        content_widget.setLayout(content_layout)
        content_widget.setStyleSheet("background-color: #101622; border: none;")

        # Bottom button area
        bottom_bar = QWidget()
        bottom_layout = QVBoxLayout()
        bottom_layout.setContentsMargins(16, 0, 16, 24)

        # Start Game button
        self.start_btn = QPushButton("Start Game")
        self.start_btn.clicked.connect(self.on_start_game)
        button_font = QFont("Manrope", 14, QFont.Bold)
        self.start_btn.setFont(button_font)
        self.start_btn.setMinimumHeight(56)
        self.start_btn.setStyleSheet("""
            QPushButton {
                background-color: #135bec;
                color: #ffffff;
                border: none;
                border-radius: 12px;
                padding: 16px 20px;
            }
            QPushButton:hover {
                background-color: #0d47b8;
            }
            QPushButton:pressed {
                background-color: #0a3a9a;
            }
        """)

        bottom_layout.addWidget(self.start_btn)
        bottom_bar.setLayout(bottom_layout)
        bottom_bar.setStyleSheet("background-color: #101622; border: none;")

        # Add all to main layout
        main_layout.addWidget(top_bar)
        main_layout.addWidget(content_widget, 1)
        main_layout.addWidget(bottom_bar)

        self.setLayout(main_layout)

        # Overall window style
        self.setStyleSheet("""
            QWidget {
                background-color: #101622;
                font-family: 'Manrope', sans-serif;
            }
        """)

    def create_instruction_card(self, icon: str, title: str, description: str):
        """Create an instruction card"""
        card = QWidget()
        card_layout = QVBoxLayout()
        card_layout.setSpacing(12)
        card_layout.setContentsMargins(16, 16, 16, 16)
        card_layout.setAlignment(Qt.AlignCenter)

        # Icon container
        icon_container = QWidget()
        icon_container.setFixedSize(48, 48)
        icon_layout = QVBoxLayout()
        icon_layout.setContentsMargins(0, 0, 0, 0)
        icon_layout.setAlignment(Qt.AlignCenter)

        icon_label = QLabel(icon)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_font = QFont("Segoe UI Emoji", 24)
        icon_label.setFont(icon_font)
        icon_label.setStyleSheet("background: transparent; border: none; color: #135bec;")

        icon_layout.addWidget(icon_label)
        icon_container.setLayout(icon_layout)
        icon_container.setStyleSheet("""
            QWidget {
                background-color: rgba(19, 91, 236, 0.2);
                border-radius: 24px;
                border: none;
            }
        """)

        # Title
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_font = QFont("Manrope", 16, QFont.Bold)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        # Description
        desc_label = QLabel(description)
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setWordWrap(True)
        desc_font = QFont("Manrope", 13)
        desc_label.setFont(desc_font)
        desc_label.setStyleSheet("color: #94a3b8; background: transparent; border: none;")

        card_layout.addWidget(icon_container, 0, Qt.AlignCenter)
        card_layout.addWidget(title_label)
        card_layout.addWidget(desc_label)

        card.setLayout(card_layout)
        card.setStyleSheet("""
            QWidget {
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(148, 163, 184, 0.2);
                border-radius: 12px;
            }
        """)

        return card

    def on_start_game(self):
        """Handle Start Game button click"""
        logger.info("Start Game clicked")
        self.start_game.emit()

    def on_back_clicked(self):
        """Handle back button click"""
        logger.info("Back button clicked in game instructions")
        self.back_clicked.emit()
