"""Star rating widget for difficulty selection"""

from PyQt5.QtWidgets import QWidget, QHBoxLayout, QPushButton
from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtGui import QFont


class StarRatingWidget(QWidget):
    """Widget for selecting 1-5 star difficulty rating"""

    rating_changed = pyqtSignal(int)  # Emits rating (1-5)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_rating = 0
        self.init_ui()

    def init_ui(self):
        layout = QHBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        layout.setAlignment(Qt.AlignCenter)

        # Create 5 star buttons with star symbols
        self.star_buttons = []
        for i in range(1, 6):
            btn = QPushButton("★")
            btn.setFixedSize(48, 48)
            btn.clicked.connect(lambda checked, rating=i: self.set_rating(rating))

            # Set font for star symbol
            star_font = QFont("Segoe UI Symbol", 28)
            btn.setFont(star_font)

            layout.addWidget(btn)
            self.star_buttons.append(btn)

        self.setLayout(layout)
        self.update_buttons()

    def set_rating(self, rating: int):
        """Set rating (1-5)"""
        if rating < 0 or rating > 5:
            return

        self.current_rating = rating
        self.update_buttons()
        self.rating_changed.emit(rating)

    def get_rating(self) -> int:
        """Get current rating"""
        return self.current_rating

    def update_buttons(self):
        """Update button appearance based on rating"""
        for i, btn in enumerate(self.star_buttons):
            rating = i + 1
            if rating <= self.current_rating:
                # Filled star (primary blue)
                btn.setStyleSheet("""
                    QPushButton {
                        background: transparent;
                        border: none;
                        color: #135bec;
                    }
                    QPushButton:hover {
                        color: #0d47b8;
                    }
                """)
            else:
                # Empty star (gray)
                btn.setStyleSheet("""
                    QPushButton {
                        background: transparent;
                        border: none;
                        color: #52525b;
                    }
                    QPushButton:hover {
                        color: #71717a;
                    }
                """)
