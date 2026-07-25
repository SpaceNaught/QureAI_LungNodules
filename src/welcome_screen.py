"""Welcome screen for the application"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QSpacerItem, QSizePolicy
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QPixmap, QPalette, QColor


class WelcomeScreen(QWidget):
    """Welcome screen shown on application startup"""

    get_started = pyqtSignal()  # Emitted when user clicks Get Started

    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
        self.setWindowTitle("Welcome to NodulePro")
        self.resize(800, 900)

    def init_ui(self):
        """Initialize UI components"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Top spacer
        main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # Hero image container
        image_label = QLabel()
        image_label.setMinimumHeight(320)
        image_label.setMaximumHeight(320)
        image_label.setAlignment(Qt.AlignCenter)
        image_label.setScaledContents(False)

        # Load the welcome image
        import os
        import sys

        # Get base path - works for both PyInstaller and normal execution
        if getattr(sys, 'frozen', False):
            # Running in PyInstaller bundle
            base_path = sys._MEIPASS
        else:
            # Running in normal Python environment
            base_path = os.path.dirname(os.path.dirname(__file__))

        image_path = os.path.join(base_path, "welcome.png")

        if os.path.exists(image_path):
            pixmap = QPixmap(image_path)
            # Scale to fit width while maintaining aspect ratio
            scaled_pixmap = pixmap.scaledToWidth(760, Qt.SmoothTransformation)
            image_label.setPixmap(scaled_pixmap)
        else:
            # Fallback if image not found
            image_label.setText("🫁")
            image_label.setStyleSheet("""
                QLabel {
                    font-size: 120px;
                    color: #135bec;
                }
            """)

        image_label.setStyleSheet("""
            QLabel {
                border-radius: 12px;
                margin: 16px;
            }
        """)
        main_layout.addWidget(image_label)

        # Title
        title = QLabel("Welcome to NodulePro")
        title.setAlignment(Qt.AlignCenter)
        title.setWordWrap(True)
        title_font = QFont("Manrope", 32, QFont.Bold)
        title.setFont(title_font)
        title.setStyleSheet("""
            QLabel {
                color: #ffffff;
                padding: 24px 16px 12px 16px;
            }
        """)
        main_layout.addWidget(title)

        # Subtitle
        subtitle = QLabel(
            "The leading platform for radiology professionals to practice "
            "identifying lung nodules on chest X-rays and CT scans."
        )
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setWordWrap(True)
        subtitle_font = QFont("Manrope", 14)
        subtitle.setFont(subtitle_font)
        subtitle.setStyleSheet("""
            QLabel {
                color: #94a3b8;
                padding: 4px 32px 12px 32px;
                line-height: 1.5;
            }
        """)
        main_layout.addWidget(subtitle)

        # Bottom spacer
        main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # Get Started Button
        button_container = QWidget()
        button_layout = QVBoxLayout()
        button_layout.setContentsMargins(16, 12, 16, 32)

        get_started_btn = QPushButton("Get Started")
        get_started_btn.clicked.connect(self.get_started.emit)
        get_started_btn.setMinimumHeight(48)
        get_started_btn.setCursor(Qt.PointingHandCursor)

        button_font = QFont("Manrope", 14, QFont.Bold)
        get_started_btn.setFont(button_font)

        get_started_btn.setStyleSheet("""
            QPushButton {
                background-color: #135bec;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px 20px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0d4ac4;
            }
            QPushButton:pressed {
                background-color: #0a3a9e;
            }
        """)

        button_layout.addWidget(get_started_btn)
        button_container.setLayout(button_layout)
        main_layout.addWidget(button_container)

        self.setLayout(main_layout)

        # Set dark background for entire widget
        self.setStyleSheet("""
            QWidget {
                background-color: #101622;
                font-family: 'Manrope', sans-serif;
            }
        """)

    def show_fullscreen_or_maximized(self):
        """Show window in fullscreen or maximized mode"""
        self.showMaximized()
