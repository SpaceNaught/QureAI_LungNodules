"""ROI drawing widget for circular nodule annotation"""

import math
from typing import Optional, Tuple
from PyQt5.QtWidgets import QLabel
from PyQt5.QtCore import pyqtSignal, Qt, QPointF
from PyQt5.QtGui import QPainter, QPen, QColor, QPixmap, QImage

from ..models.roi_data import ROIData


class ROIDrawer(QLabel):
    """Widget for drawing and editing circular ROIs on images"""

    roi_changed = pyqtSignal(object)  # Emits ROI dict or list of ROI dicts when finalized

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMouseTracking(True)
        self.setScaledContents(False)

        # Image data
        self.original_pixmap: Optional[QPixmap] = None
        self.image_width = 0
        self.image_height = 0

        # Display scaling
        self.display_scale = 1.0
        self.display_offset_x = 0
        self.display_offset_y = 0

        # Drawing state
        self.drawing_state = "idle"  # idle, drawing
        self.temp_center: Optional[Tuple[float, float]] = None
        self.temp_radius = 0.0

        # Finalized ROIs (support multiple ROIs)
        self.finalized_rois: list[ROIData] = []

    def set_image(self, pixmap: QPixmap):
        """Set image to display"""
        self.original_pixmap = pixmap
        self.image_width = pixmap.width()
        self.image_height = pixmap.height()
        self.update_display()

    def set_roi(self, roi):
        """Set existing ROI(s) for editing - accepts single ROI or list"""
        if roi is None:
            self.finalized_rois = []
        elif isinstance(roi, list):
            self.finalized_rois = roi.copy()
        else:
            # Single ROI - convert to list
            self.finalized_rois = [roi]
        self.update()

    def clear_roi(self):
        """Clear all ROIs"""
        self.finalized_rois = []
        self.temp_center = None
        self.temp_radius = 0
        self.drawing_state = "idle"
        self.update()

    def get_roi(self):
        """Get current finalized ROI(s) - returns single ROI or None for backwards compatibility"""
        if len(self.finalized_rois) == 0:
            return None
        elif len(self.finalized_rois) == 1:
            return self.finalized_rois[0]
        else:
            # Multiple ROIs - return list
            return self.finalized_rois

    def get_all_rois(self) -> list[ROIData]:
        """Get all finalized ROIs as a list"""
        return self.finalized_rois.copy()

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
        """Handle mouse press - start drawing ROI"""
        if not self.original_pixmap:
            return

        if event.button() == Qt.LeftButton:
            # Convert to image coordinates
            img_x, img_y = self.widget_to_image_coords(event.x(), event.y())

            # Check if within image bounds
            if 0 <= img_x <= self.image_width and 0 <= img_y <= self.image_height:
                # If Ctrl is NOT held, clear existing ROIs before drawing new one
                if not (event.modifiers() & Qt.ControlModifier):
                    self.finalized_rois = []

                self.temp_center = (img_x, img_y)
                self.temp_radius = 0
                self.drawing_state = "drawing"
                self.update()

        elif event.button() == Qt.RightButton:
            # Right click to clear all ROIs
            self.clear_roi()

    def mouseMoveEvent(self, event):
        """Handle mouse move - update radius while drawing"""
        if self.drawing_state == "drawing" and self.temp_center:
            # Convert to image coordinates
            img_x, img_y = self.widget_to_image_coords(event.x(), event.y())

            # Calculate radius
            dx = img_x - self.temp_center[0]
            dy = img_y - self.temp_center[1]
            self.temp_radius = math.sqrt(dx * dx + dy * dy)

            self.update()

    def mouseReleaseEvent(self, event):
        """Handle mouse release - finalize ROI"""
        if event.button() == Qt.LeftButton and self.drawing_state == "drawing":
            if self.temp_radius > 5:  # Minimum radius to avoid accidental clicks
                # Create new ROI
                new_roi = ROIData(
                    center_x=self.temp_center[0],
                    center_y=self.temp_center[1],
                    radius=self.temp_radius,
                    image_width=self.image_width,
                    image_height=self.image_height
                )

                # Add to list of finalized ROIs
                self.finalized_rois.append(new_roi)

                # Emit signal with all ROIs
                if len(self.finalized_rois) == 1:
                    self.roi_changed.emit(new_roi.to_dict())
                else:
                    self.roi_changed.emit([roi.to_dict() for roi in self.finalized_rois])

            # Reset drawing state
            self.drawing_state = "idle"
            self.temp_center = None
            self.temp_radius = 0
            self.update()

    def paintEvent(self, event):
        """Paint widget with image and ROI"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Fill background
        painter.fillRect(self.rect(), QColor(30, 30, 30))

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

        # Draw temporary ROI (while drawing)
        if self.drawing_state == "drawing" and self.temp_center and self.temp_radius > 0:
            self._draw_circle(
                painter,
                self.temp_center[0], self.temp_center[1], self.temp_radius,
                color=QColor(255, 255, 0, 200),  # Yellow
                line_width=2,
                dashed=True
            )

        # Draw all finalized ROIs
        for roi in self.finalized_rois:
            self._draw_circle(
                painter,
                roi.center_x,
                roi.center_y,
                roi.radius,
                color=QColor(0, 255, 0, 255),  # Green
                line_width=3,
                dashed=False
            )

            # Draw center marker
            wx, wy = self.image_to_widget_coords(roi.center_x, roi.center_y)
            painter.setPen(QPen(QColor(0, 255, 0), 2))
            painter.drawLine(int(wx - 5), int(wy), int(wx + 5), int(wy))
            painter.drawLine(int(wx), int(wy - 5), int(wx), int(wy + 5))

    def _draw_circle(self, painter: QPainter, center_x: float, center_y: float,
                     radius: float, color: QColor, line_width: int, dashed: bool):
        """Draw a circle on the painter"""
        # Convert to widget coordinates
        wx, wy = self.image_to_widget_coords(center_x, center_y)
        widget_radius = radius * self.display_scale

        # Set pen
        pen = QPen(color, line_width)
        if dashed:
            pen.setStyle(Qt.DashLine)
        painter.setPen(pen)
        painter.setBrush(Qt.NoBrush)

        # Draw circle
        painter.drawEllipse(
            QPointF(wx, wy),
            widget_radius,
            widget_radius
        )
