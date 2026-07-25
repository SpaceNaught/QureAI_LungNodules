"""Dual image viewer for displaying XR and CT side-by-side"""

from PyQt5.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QLabel
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap

from .roi_drawer import ROIDrawer


class DualImageViewer(QWidget):
    """Widget to display XR and CT images side-by-side with ROI drawing on XR"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()

    def init_ui(self):
        """Initialize UI components"""
        main_layout = QHBoxLayout()
        main_layout.setSpacing(16)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Left side: XR with ROI drawing
        self.xr_viewer = ROIDrawer()
        self.xr_viewer.setMinimumSize(300, 300)
        self.xr_viewer.setStyleSheet("""
            QWidget {
                background-color: rgba(0, 0, 0, 0.3);
                border-radius: 12px;
                border: none;
            }
        """)

        # Right side: CT (reference)
        self.ct_viewer = QLabel()
        self.ct_viewer.setMinimumSize(300, 300)
        self.ct_viewer.setAlignment(Qt.AlignCenter)
        self.ct_viewer.setScaledContents(False)
        self.ct_viewer.setStyleSheet("""
            QLabel {
                background-color: rgba(0, 0, 0, 0.3);
                border-radius: 12px;
                border: none;
            }
        """)

        # Add both sides to main layout
        main_layout.addWidget(self.xr_viewer, 1)
        main_layout.addWidget(self.ct_viewer, 1)

        self.setLayout(main_layout)

        # Store original pixmaps for proper resizing
        self.original_xr_pixmap = None
        self.original_ct_pixmap = None

    def set_images(self, xr_pixmap: QPixmap, ct_pixmap: QPixmap):
        """
        Set both XR and CT images

        Args:
            xr_pixmap: X-ray image
            ct_pixmap: CT scan image
        """
        # Store original pixmaps
        self.original_xr_pixmap = xr_pixmap
        self.original_ct_pixmap = ct_pixmap

        # Set XR with ROI drawing capability
        self.xr_viewer.set_image(xr_pixmap)

        # Set CT (scaled to fit)
        self._update_ct_image()

    def _update_ct_image(self):
        """Update CT image scaling based on current widget size"""
        if self.original_ct_pixmap and not self.original_ct_pixmap.isNull():
            scaled_ct = self.original_ct_pixmap.scaled(
                self.ct_viewer.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.ct_viewer.setPixmap(scaled_ct)

    def get_roi_drawer(self) -> ROIDrawer:
        """Get the ROI drawer widget"""
        return self.xr_viewer

    def resizeEvent(self, event):
        """Handle resize - update image scaling"""
        super().resizeEvent(event)
        # Re-scale CT image when window resizes
        self._update_ct_image()
