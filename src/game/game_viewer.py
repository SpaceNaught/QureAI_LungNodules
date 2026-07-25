"""Game image viewer with click capture for nodule identification"""

from typing import Optional, Tuple
from PyQt5.QtWidgets import QLabel
from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtGui import QPainter, QPen, QColor, QPixmap


class GameImageViewer(QLabel):
    """Widget for displaying XR image and capturing player clicks"""

    click_registered = pyqtSignal(float, float)  # Emits (x, y) in image coordinates

    def __init__(self, parent=None):
        super().__init__(parent)
        from PyQt5.QtWidgets import QSizePolicy

        self.setAlignment(Qt.AlignCenter)
        self.setScaledContents(False)
        self.setMinimumSize(300, 400)  # 3:4 aspect ratio minimum

        # Allow widget to expand
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.setStyleSheet("""
            QLabel {
                background-color: rgba(0, 0, 0, 0.3);
                border-radius: 8px;
                border: none;
            }
        """)

        # Image data
        self.original_pixmap: Optional[QPixmap] = None
        self.image_width = 0
        self.image_height = 0

        # Display scaling
        self.display_scale = 1.0
        self.display_offset_x = 0
        self.display_offset_y = 0

        # Click state
        self.click_position: Optional[Tuple[float, float]] = None  # Image coordinates
        self.click_enabled = True

    def set_image(self, pixmap: QPixmap):
        """Set image to display"""
        self.original_pixmap = pixmap
        self.image_width = pixmap.width()
        self.image_height = pixmap.height()
        self.click_position = None
        self.click_enabled = True
        self.update_display()

    def enable_clicking(self, enabled: bool):
        """Enable or disable click capture"""
        self.click_enabled = enabled
        if not enabled:
            self.setCursor(Qt.ForbiddenCursor)
        else:
            self.setCursor(Qt.CrossCursor)

    def get_click_position(self) -> Optional[Tuple[float, float]]:
        """Get click position in image coordinates"""
        return self.click_position

    def clear_click(self):
        """Clear click marker"""
        self.click_position = None
        self.update()

    def update_display(self):
        """Update display with current scaling"""
        if not self.original_pixmap:
            return

        # Calculate scaling to fit widget
        widget_width = self.width()
        widget_height = self.height()

        if widget_width == 0 or widget_height == 0:
            return

        # Scale to fit while maintaining aspect ratio
        scale_x = widget_width / self.image_width
        scale_y = widget_height / self.image_height
        self.display_scale = min(scale_x, scale_y)

        # Calculate offset to center image
        scaled_width = self.image_width * self.display_scale
        scaled_height = self.image_height * self.display_scale
        self.display_offset_x = (widget_width - scaled_width) / 2
        self.display_offset_y = (widget_height - scaled_height) / 2

        self.update()

    def resizeEvent(self, event):
        """Handle widget resize"""
        super().resizeEvent(event)
        self.update_display()

    def widget_to_image_coords(self, wx: float, wy: float) -> Tuple[float, float]:
        """Convert widget coordinates to image coordinates"""
        ix = (wx - self.display_offset_x) / self.display_scale
        iy = (wy - self.display_offset_y) / self.display_scale
        return (ix, iy)

    def image_to_widget_coords(self, ix: float, iy: float) -> Tuple[float, float]:
        """Convert image coordinates to widget coordinates"""
        wx = ix * self.display_scale + self.display_offset_x
        wy = iy * self.display_scale + self.display_offset_y
        return (wx, wy)

    def mousePressEvent(self, event):
        """Handle mouse click"""
        if not self.click_enabled or not self.original_pixmap:
            return

        if event.button() == Qt.LeftButton:
            # Convert to image coordinates
            img_x, img_y = self.widget_to_image_coords(event.x(), event.y())

            # Check if within image bounds
            if 0 <= img_x <= self.image_width and 0 <= img_y <= self.image_height:
                self.click_position = (img_x, img_y)
                self.update()
                self.click_registered.emit(img_x, img_y)

    def paintEvent(self, event):
        """Paint widget with image and click marker"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Fill background (dark theme)
        painter.fillRect(self.rect(), QColor(16, 22, 34))  # #101622

        if not self.original_pixmap:
            return

        # Draw scaled image
        scaled_pixmap = self.original_pixmap.scaled(
            int(self.image_width * self.display_scale),
            int(self.image_height * self.display_scale),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        painter.drawPixmap(
            int(self.display_offset_x),
            int(self.display_offset_y),
            scaled_pixmap
        )

        # Draw click marker (blue dot with glow)
        if self.click_position:
            wx, wy = self.image_to_widget_coords(
                self.click_position[0],
                self.click_position[1]
            )

            # Draw outer glow (larger, semi-transparent)
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor(19, 91, 236, 76))  # #135bec with 30% opacity
            painter.drawEllipse(int(wx - 12), int(wy - 12), 24, 24)

            # Draw inner dot (solid blue with white border)
            painter.setPen(QPen(QColor(255, 255, 255), 2))  # White border
            painter.setBrush(QColor(19, 91, 236))  # #135bec solid
            painter.drawEllipse(int(wx - 6), int(wy - 6), 12, 12)
