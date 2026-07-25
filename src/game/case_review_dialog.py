"""Dialog for reviewing past game cases"""

import os
import logging
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel,
                             QPushButton, QSizePolicy)
from PyQt5.QtCore import Qt, QPointF
from PyQt5.QtGui import QPixmap, QPainter, QPen, QColor, QFont

logger = logging.getLogger(__name__)


class CaseReviewDialog(QDialog):
    """Dialog to review a previously answered case"""

    def __init__(self, result_data: dict, data_dir: str, parent=None):
        """
        Initialize review dialog

        Args:
            result_data: Result dictionary from session (includes pair_id, click, ROI, etc.)
            data_dir: Base data directory
            parent: Parent widget
        """
        super().__init__(parent)
        self.result_data = result_data
        self.data_dir = data_dir

        # Store original pixmaps for rescaling
        self.xr_original_pixmap = None
        self.ct_original_pixmap = None

        self.setWindowTitle(f"Review: Case #{result_data['pair_id']}")
        self.resize(900, 800)

        self.init_ui()
        self.load_and_display_case()

    def init_ui(self):
        """Initialize UI components"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(24, 24, 24, 24)
        main_layout.setSpacing(20)

        # Title section
        title_layout = QHBoxLayout()

        title = QLabel(f"Case #{self.result_data['pair_id']}")
        title.setAlignment(Qt.AlignLeft)
        title_font = QFont("Manrope", 20, QFont.Bold)
        title.setFont(title_font)
        title.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        # Result badge
        self.result_badge = QLabel()
        result_font = QFont("Manrope", 16, QFont.Bold)
        self.result_badge.setFont(result_font)
        self.result_badge.setAlignment(Qt.AlignCenter)
        self.result_badge.setFixedHeight(40)
        self.result_badge.setStyleSheet("""
            QLabel {
                padding: 8px 16px;
                border-radius: 8px;
                border: none;
            }
        """)

        title_layout.addWidget(title)
        title_layout.addStretch()
        title_layout.addWidget(self.result_badge)

        # Images side-by-side
        images_layout = QHBoxLayout()
        images_layout.setSpacing(16)

        # Left: XR with ROI and player marker
        xr_layout = QVBoxLayout()
        xr_layout.setSpacing(8)

        xr_title = QLabel("X-Ray with Your Answer")
        xr_title.setAlignment(Qt.AlignCenter)
        xr_title_font = QFont("Manrope", 13, QFont.DemiBold)
        xr_title.setFont(xr_title_font)
        xr_title.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        self.xr_result_label = QLabel()
        self.xr_result_label.setAlignment(Qt.AlignCenter)
        self.xr_result_label.setScaledContents(False)
        self.xr_result_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.xr_result_label.setMinimumSize(300, 300)
        self.xr_result_label.setStyleSheet("background-color: #1e1e1e; border: 2px solid #10b981; border-radius: 8px;")

        xr_layout.addWidget(xr_title)
        xr_layout.addWidget(self.xr_result_label, 1)

        # Right: CT scan
        ct_layout = QVBoxLayout()
        ct_layout.setSpacing(8)

        ct_title = QLabel("CT Scan (Reference)")
        ct_title.setAlignment(Qt.AlignCenter)
        ct_title_font = QFont("Manrope", 13, QFont.DemiBold)
        ct_title.setFont(ct_title_font)
        ct_title.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        self.ct_result_label = QLabel()
        self.ct_result_label.setAlignment(Qt.AlignCenter)
        self.ct_result_label.setScaledContents(False)
        self.ct_result_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.ct_result_label.setMinimumSize(300, 300)
        self.ct_result_label.setStyleSheet("background-color: #1e1e1e; border: 2px solid #60a5fa; border-radius: 8px;")

        ct_layout.addWidget(ct_title)
        ct_layout.addWidget(self.ct_result_label, 1)

        images_layout.addLayout(xr_layout)
        images_layout.addLayout(ct_layout)

        # Stats
        self.stats_label = QLabel()
        self.stats_label.setAlignment(Qt.AlignCenter)
        stats_font = QFont("Manrope", 13)
        self.stats_label.setFont(stats_font)
        self.stats_label.setStyleSheet("color: #e5e7eb; background: transparent; border: none; padding: 10px;")

        # Legend
        legend_layout = QHBoxLayout()
        legend_layout.setSpacing(20)
        legend_layout.setAlignment(Qt.AlignCenter)

        # Green circle legend
        green_legend = QLabel("🟢 Correct ROI")
        green_font = QFont("Manrope", 12)
        green_legend.setFont(green_font)
        green_legend.setStyleSheet("color: #10b981; background: transparent; border: none;")

        # Red X legend
        red_legend = QLabel("🔴 Your Click")
        red_font = QFont("Manrope", 12)
        red_legend.setFont(red_font)
        red_legend.setStyleSheet("color: #ef4444; background: transparent; border: none;")

        legend_layout.addWidget(green_legend)
        legend_layout.addWidget(red_legend)

        # Close button
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(self.accept)
        close_btn_font = QFont("Manrope", 14, QFont.Bold)
        close_btn.setFont(close_btn_font)
        close_btn.setMinimumHeight(48)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #374151;
                color: #ffffff;
                border: none;
                border-radius: 8px;
                padding: 12px 20px;
            }
            QPushButton:hover {
                background-color: #4b5563;
            }
            QPushButton:pressed {
                background-color: #1f2937;
            }
        """)

        main_layout.addLayout(title_layout)
        main_layout.addLayout(images_layout, 1)
        main_layout.addLayout(legend_layout)
        main_layout.addWidget(self.stats_label)
        main_layout.addWidget(close_btn)

        self.setLayout(main_layout)

        # Overall dialog style
        self.setStyleSheet("""
            QDialog {
                background-color: #101622;
                font-family: 'Manrope', sans-serif;
            }
        """)

    def load_and_display_case(self):
        """Load the case images and display with overlays"""
        try:
            # Load the image pair
            from ..core.data_manager import DataManager
            from ..core.image_loader import get_image_loader

            data_manager = DataManager(self.data_dir)

            # Load dataset index to get image paths
            if not data_manager.load_dataset_index():
                logger.error("Failed to load dataset index")
                self._show_error("Could not load dataset index")
                return

            # Find the image pair
            pair_id = self.result_data['pair_id']
            image_pair = None
            for pair in data_manager.image_pairs:
                if pair.pair_id == pair_id:
                    image_pair = pair
                    break

            if not image_pair:
                logger.error(f"Image pair {pair_id} not found")
                self._show_error(f"Image pair {pair_id} not found")
                return

            # Load images
            image_loader = get_image_loader()
            xr_pixmap = image_loader.load_image(image_pair.xr_path)
            ct_pixmap = image_loader.load_image(image_pair.ct_path)

            if xr_pixmap is None or ct_pixmap is None:
                logger.error("Failed to load images")
                self._show_error("Failed to load images")
                return

            # Get result data
            click_x = self.result_data['click_x']
            click_y = self.result_data['click_y']
            correct_roi = self.result_data['correct_roi']
            was_correct = self.result_data['was_correct']
            difficulty = self.result_data['difficulty']
            distance = self.result_data['distance_from_center']

            # Create XR with overlays
            self.xr_original_pixmap = self._create_result_image(
                xr_pixmap, correct_roi, (click_x, click_y)
            )
            self.ct_original_pixmap = ct_pixmap

            # Update displayed images
            self._update_image_displays()

            # Update result badge
            if was_correct:
                self.result_badge.setText("✓ Correct")
                self.result_badge.setStyleSheet("""
                    QLabel {
                        background-color: rgba(16, 185, 129, 0.2);
                        color: #10b981;
                        padding: 8px 16px;
                        border-radius: 8px;
                        border: none;
                    }
                """)
            else:
                self.result_badge.setText("✗ Incorrect")
                self.result_badge.setStyleSheet("""
                    QLabel {
                        background-color: rgba(239, 68, 68, 0.2);
                        color: #ef4444;
                        padding: 8px 16px;
                        border-radius: 8px;
                        border: none;
                    }
                """)

            # Update stats
            stars = "⭐" * difficulty
            self.stats_label.setText(
                f"Difficulty: {stars}\n"
                f"Distance from center: {distance:.1f} pixels"
            )

        except Exception as e:
            logger.error(f"Error loading case: {e}", exc_info=True)
            self._show_error(f"Error loading case: {e}")

    def _show_error(self, message: str):
        """Show error message in the dialog"""
        self.stats_label.setText(f"Error: {message}")
        self.stats_label.setStyleSheet("color: #ef4444; background: transparent; border: none; padding: 10px;")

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
