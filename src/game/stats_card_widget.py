"""Reusable stats card widget for displaying statistics"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class StatsCardWidget(QWidget):
    """Card widget for displaying a statistic"""

    def __init__(self, title: str, value: str, subtitle: str = "", parent=None):
        super().__init__(parent)
        self.init_ui(title, value, subtitle)

    def init_ui(self, title: str, value: str, subtitle: str):
        """Initialize UI components"""
        layout = QVBoxLayout()
        layout.setSpacing(4)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setAlignment(Qt.AlignCenter)

        # Title label
        title_label = QLabel(title)
        title_font = QFont("Manrope", 11)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        # Value label (large number)
        self.value_label = QLabel(value)
        value_font = QFont("Manrope", 28, QFont.Bold)
        self.value_label.setFont(value_font)
        self.value_label.setAlignment(Qt.AlignCenter)
        self.value_label.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        # Subtitle label (optional)
        if subtitle:
            self.subtitle_label = QLabel(subtitle)
            subtitle_font = QFont("Manrope", 10)
            self.subtitle_label.setFont(subtitle_font)
            self.subtitle_label.setAlignment(Qt.AlignCenter)
            self.subtitle_label.setStyleSheet("color: #94a3b8; background: transparent; border: none;")
        else:
            self.subtitle_label = None

        # Add widgets to layout
        layout.addWidget(title_label)
        layout.addWidget(self.value_label)
        if self.subtitle_label:
            layout.addWidget(self.subtitle_label)

        self.setLayout(layout)

        # Card styling
        self.setStyleSheet("""
            QWidget {
                background-color: rgba(255, 255, 255, 0.05);
                border-radius: 12px;
                border: none;
            }
        """)

    def set_value(self, value: str):
        """Update the value displayed"""
        self.value_label.setText(value)
