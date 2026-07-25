"""Circular progress widget for displaying accuracy percentage"""

import math
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt5.QtCore import Qt, QRectF
from PyQt5.QtGui import QPainter, QPen, QColor, QFont


class CircularProgressWidget(QWidget):
    """Custom widget to display circular progress chart"""

    def __init__(self, percentage: float, parent=None):
        super().__init__(parent)
        self.percentage = percentage  # 0.0 to 1.0
        self.setFixedSize(140, 140)

        # Set up layout for center text
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setAlignment(Qt.AlignCenter)

        # Center text container
        text_widget = QWidget()
        text_layout = QVBoxLayout()
        text_layout.setSpacing(0)
        text_layout.setAlignment(Qt.AlignCenter)
        text_layout.setContentsMargins(0, 0, 0, 0)

        # Percentage label
        self.percent_label = QLabel(f"{int(percentage * 100)}%")
        percent_font = QFont("Manrope", 24, QFont.Bold)
        self.percent_label.setFont(percent_font)
        self.percent_label.setAlignment(Qt.AlignCenter)
        self.percent_label.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        # Subtitle label
        self.subtitle_label = QLabel("Accuracy")
        subtitle_font = QFont("Manrope", 10)
        self.subtitle_label.setFont(subtitle_font)
        self.subtitle_label.setAlignment(Qt.AlignCenter)
        self.subtitle_label.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        text_layout.addWidget(self.percent_label)
        text_layout.addWidget(self.subtitle_label)
        text_widget.setLayout(text_layout)
        text_widget.setStyleSheet("background: transparent;")

        layout.addWidget(text_widget)
        self.setLayout(layout)

        self.setStyleSheet("background: transparent;")

    def set_percentage(self, percentage: float):
        """Update the percentage value"""
        self.percentage = percentage
        self.percent_label.setText(f"{int(percentage * 100)}%")
        self.update()

    def paintEvent(self, event):
        """Paint the circular progress chart"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Draw on the widget background
        width = self.width()
        height = self.height()
        center_x = width / 2
        center_y = height / 2
        radius = min(width, height) / 2 - 15  # Leave margin for stroke

        # Background circle (gray)
        pen_bg = QPen(QColor("#374151"))
        pen_bg.setWidth(10)
        pen_bg.setCapStyle(Qt.RoundCap)
        painter.setPen(pen_bg)
        painter.setBrush(Qt.NoBrush)

        # Draw background circle
        rect = QRectF(center_x - radius, center_y - radius, radius * 2, radius * 2)
        painter.drawEllipse(rect)

        # Progress arc (blue)
        pen_progress = QPen(QColor("#135bec"))
        pen_progress.setWidth(10)
        pen_progress.setCapStyle(Qt.RoundCap)
        painter.setPen(pen_progress)

        # Calculate span angle (percentage of 360 degrees)
        # Start at top (-90 degrees), draw clockwise
        start_angle = -90 * 16  # Qt uses 16ths of a degree
        span_angle = int(self.percentage * 360 * 16)

        # Draw progress arc
        painter.drawArc(rect, start_angle, span_angle)
