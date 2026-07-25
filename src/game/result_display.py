"""Result display for showing game answers"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt, pyqtSignal, QPointF
from PyQt5.QtGui import QPixmap, QPainter, QPen, QColor


class ResultDisplay(QWidget):
    """Widget to display game results after submission"""

    next_question = pyqtSignal()  # Emitted when user clicks Next

    def __init__(self, parent=None):
        super().__init__(parent)
        # Store original pixmaps for rescaling
        self.xr_original_pixmap = None
        self.ct_original_pixmap = None
        self.init_ui()

    def init_ui(self):
        """Initialize UI components"""
        from PyQt5.QtWidgets import QSizePolicy
        from PyQt5.QtGui import QFont

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(16, 16, 16, 16)
        main_layout.setSpacing(16)

        # Result message
        self.result_label = QLabel()
        self.result_label.setAlignment(Qt.AlignCenter)
        result_font = QFont("Manrope", 24, QFont.Bold)
        self.result_label.setFont(result_font)
        self.result_label.setStyleSheet("color: #ffffff; background: transparent; border: none; padding: 10px;")

        # Images side-by-side
        images_layout = QHBoxLayout()
        images_layout.setSpacing(16)

        # Left: XR with ROI and player marker
        xr_layout = QVBoxLayout()
        xr_layout.setSpacing(8)

        xr_title = QLabel("X-Ray with Answer")
        xr_title.setAlignment(Qt.AlignCenter)
        xr_title_font = QFont("Manrope", 12, QFont.DemiBold)
        xr_title.setFont(xr_title_font)
        xr_title.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        self.xr_result_label = QLabel()
        self.xr_result_label.setAlignment(Qt.AlignCenter)
        self.xr_result_label.setScaledContents(False)
        self.xr_result_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.xr_result_label.setMinimumSize(200, 200)
        self.xr_result_label.setStyleSheet("background-color: #1e1e1e; border: 2px solid #10b981; border-radius: 8px;")

        xr_layout.addWidget(xr_title)
        xr_layout.addWidget(self.xr_result_label, 1)

        # Right: CT scan
        ct_layout = QVBoxLayout()
        ct_layout.setSpacing(8)

        ct_title = QLabel("CT Scan (Reference)")
        ct_title.setAlignment(Qt.AlignCenter)
        ct_title_font = QFont("Manrope", 12, QFont.DemiBold)
        ct_title.setFont(ct_title_font)
        ct_title.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        self.ct_result_label = QLabel()
        self.ct_result_label.setAlignment(Qt.AlignCenter)
        self.ct_result_label.setScaledContents(False)
        self.ct_result_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.ct_result_label.setMinimumSize(200, 200)
        self.ct_result_label.setStyleSheet("background-color: #1e1e1e; border: 2px solid #60a5fa; border-radius: 8px;")

        ct_layout.addWidget(ct_title)
        ct_layout.addWidget(self.ct_result_label, 1)

        images_layout.addLayout(xr_layout)
        images_layout.addLayout(ct_layout)

        # Stats
        self.stats_label = QLabel()
        self.stats_label.setAlignment(Qt.AlignCenter)
        stats_font = QFont("Manrope", 14)
        self.stats_label.setFont(stats_font)
        self.stats_label.setStyleSheet("color: #e5e7eb; background: transparent; border: none; padding: 10px;")

        # Next button
        self.next_btn = QPushButton("Next Question")
        self.next_btn.clicked.connect(self.next_question.emit)
        next_btn_font = QFont("Manrope", 14, QFont.Bold)
        self.next_btn.setFont(next_btn_font)
        self.next_btn.setMinimumHeight(48)
        self.next_btn.setStyleSheet("""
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
        """)

        main_layout.addWidget(self.result_label)
        main_layout.addLayout(images_layout, 1)
        main_layout.addWidget(self.stats_label)
        main_layout.addWidget(self.next_btn)

        self.setLayout(main_layout)

        # Overall widget style
        self.setStyleSheet("background-color: #101622;")

    def show_result(self, xr_pixmap: QPixmap, ct_pixmap: QPixmap,
                   correct_roi: dict, click_pos: tuple,
                   was_correct: bool, difficulty: int, distance: float):
        """
        Display result

        Args:
            xr_pixmap: X-ray image
            ct_pixmap: CT scan image
            correct_roi: ROI dict with center_x, center_y, radius
            click_pos: (x, y) tuple of player's click
            was_correct: Whether answer was correct
            difficulty: Difficulty rating (1-5)
            distance: Distance from click to ROI center
        """
        from PyQt5.QtGui import QFont

        # Create XR with overlays
        self.xr_original_pixmap = self._create_result_image(xr_pixmap, correct_roi, click_pos)
        self.ct_original_pixmap = ct_pixmap

        # Update displayed images
        self._update_image_displays()

        # Result message
        if was_correct:
            self.result_label.setText("✓ CORRECT!")
            result_font = QFont("Manrope", 24, QFont.Bold)
            self.result_label.setFont(result_font)
            self.result_label.setStyleSheet("color: #10b981; background: transparent; border: none; padding: 10px;")
        else:
            self.result_label.setText("✗ INCORRECT")
            result_font = QFont("Manrope", 24, QFont.Bold)
            self.result_label.setFont(result_font)
            self.result_label.setStyleSheet("color: #ef4444; background: transparent; border: none; padding: 10px;")

        # Stats
        stars = "⭐" * difficulty
        points = "+1 point" if was_correct else "+0 points"
        self.stats_label.setText(
            f"Difficulty: {stars}\n"
            f"Distance from center: {distance:.1f} pixels\n"
            f"{points}"
        )

    def _update_image_displays(self):
        """Update image displays with proper scaling"""
        if self.xr_original_pixmap:
            scaled_xr = self.xr_original_pixmap.scaled(
                self.xr_result_label.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.xr_result_label.setPixmap(scaled_xr)

        if self.ct_original_pixmap:
            scaled_ct = self.ct_original_pixmap.scaled(
                self.ct_result_label.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.ct_result_label.setPixmap(scaled_ct)

    def resizeEvent(self, event):
        """Handle resize to rescale images"""
        super().resizeEvent(event)
        self._update_image_displays()

    def _create_result_image(self, xr_pixmap: QPixmap, correct_roi: dict, click_pos: tuple) -> QPixmap:
        """Create image with ROI circle and click marker overlaid"""
        result_pixmap = QPixmap(xr_pixmap.size())
        result_pixmap.fill(Qt.transparent)

        painter = QPainter(result_pixmap)
        painter.setRenderHint(QPainter.Antialiasing)

        # Draw original image
        painter.drawPixmap(0, 0, xr_pixmap)

        # Draw correct ROI (green circle)
        painter.setPen(QPen(QColor(0, 255, 0), 3))
        painter.setBrush(Qt.NoBrush)
        painter.drawEllipse(
            QPointF(correct_roi['center_x'], correct_roi['center_y']),
            correct_roi['radius'],
            correct_roi['radius']
        )

        # Draw player's click (red marker)
        painter.setPen(QPen(QColor(255, 0, 0), 3))
        painter.setBrush(QColor(255, 0, 0))

        click_x, click_y = click_pos
        size = 10

        # X marker
        painter.drawLine(int(click_x - size), int(click_y - size), int(click_x + size), int(click_y + size))
        painter.drawLine(int(click_x - size), int(click_y + size), int(click_x + size), int(click_y - size))

        # Circle
        painter.setBrush(Qt.NoBrush)
        painter.drawEllipse(int(click_x - size), int(click_y - size), size * 2, size * 2)

        painter.end()
        return result_pixmap
