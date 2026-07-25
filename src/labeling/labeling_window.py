"""Main labeling window for annotating lung nodules"""

import os
import logging
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QFileDialog, QStatusBar)
from PyQt5.QtCore import Qt, pyqtSignal

from .image_viewer import DualImageViewer
from .rating_widget import StarRatingWidget
from ..core.data_manager import DataManager
from ..core.image_loader import get_image_loader
from ..core.roi_manager import ROIManager
from ..models.annotation import Annotation
from ..models.roi_data import ROIData
from ..utils import message_box

logger = logging.getLogger(__name__)


class LabelingWindow(QWidget):
    """Window for labeling lung nodules with ROI and difficulty"""

    back_clicked = pyqtSignal()  # Signal emitted when back button is clicked

    def __init__(self, data_dir: str):
        super().__init__()
        self.data_dir = data_dir
        self.data_manager = DataManager(data_dir)
        self.image_loader = get_image_loader()
        self.roi_manager = ROIManager()

        self.current_index = 0
        self.current_pair = None
        self.current_annotation = None

        self.init_ui()
        self.setWindowTitle("Lung Nodule Labeling")
        self.resize(1400, 900)

    def init_ui(self):
        """Initialize UI components"""
        from PyQt5.QtGui import QFont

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
                color: #9ca3af;
                font-size: 20px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.1);
                border-radius: 20px;
            }
        """)

        # Progress label (centered)
        self.progress_label = QLabel("Case 0 of 0")
        self.progress_label.setAlignment(Qt.AlignCenter)
        progress_font = QFont("Manrope", 16, QFont.Bold)
        self.progress_label.setFont(progress_font)
        self.progress_label.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        # Spacer to balance layout
        spacer = QWidget()
        spacer.setFixedSize(40, 40)

        top_bar_layout.addWidget(back_btn)
        top_bar_layout.addStretch()
        top_bar_layout.addWidget(self.progress_label)
        top_bar_layout.addStretch()
        top_bar_layout.addWidget(spacer)

        top_bar.setLayout(top_bar_layout)
        top_bar.setStyleSheet("""
            QWidget {
                background-color: #101622;
                border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            }
        """)

        # Main content area
        content_widget = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(16, 16, 16, 16)
        content_layout.setSpacing(16)

        # Image viewers container
        images_container = QWidget()
        images_layout = QHBoxLayout()
        images_layout.setSpacing(16)

        # Chest X-ray container
        xr_container = QWidget()
        xr_layout = QVBoxLayout()
        xr_layout.setSpacing(8)

        xr_label = QLabel("Chest X-ray")
        xr_label.setAlignment(Qt.AlignCenter)
        xr_label_font = QFont("Manrope", 12, QFont.DemiBold)
        xr_label.setFont(xr_label_font)
        xr_label.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        xr_layout.addWidget(xr_label)

        # CT Scan container
        ct_container = QWidget()
        ct_layout = QVBoxLayout()
        ct_layout.setSpacing(8)

        ct_label = QLabel("CT Scan")
        ct_label.setAlignment(Qt.AlignCenter)
        ct_label_font = QFont("Manrope", 12, QFont.DemiBold)
        ct_label.setFont(ct_label_font)
        ct_label.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        ct_layout.addWidget(ct_label)

        # Image viewer (XR + CT side-by-side)
        self.image_viewer = DualImageViewer()
        self.image_viewer.setStyleSheet("background: transparent; border: none;")

        # Connect ROI changed signal
        self.image_viewer.get_roi_drawer().roi_changed.connect(self.on_roi_changed)

        # Add image viewer to both containers
        images_layout.addWidget(xr_label, 0)
        images_layout.addWidget(self.image_viewer, 1)
        images_layout.addWidget(ct_label, 0)

        # Simpler layout - just add the viewer which already has both images
        images_container_simple = QWidget()
        images_container_simple.setLayout(images_layout)
        images_container_simple.setStyleSheet("background: transparent; border: none;")

        # Actually, let me restructure this properly
        # The DualImageViewer already handles both images, so I just need labels above
        viewer_container = QWidget()
        viewer_layout = QVBoxLayout()
        viewer_layout.setSpacing(8)
        viewer_layout.setContentsMargins(0, 0, 0, 0)

        # Labels row
        labels_row = QWidget()
        labels_layout = QHBoxLayout()
        labels_layout.setContentsMargins(0, 0, 0, 0)
        labels_layout.setSpacing(16)

        xr_label_top = QLabel("Chest X-ray")
        xr_label_top.setAlignment(Qt.AlignCenter)
        xr_label_font = QFont("Manrope", 12, QFont.DemiBold)
        xr_label_top.setFont(xr_label_font)
        xr_label_top.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        ct_label_top = QLabel("CT Scan")
        ct_label_top.setAlignment(Qt.AlignCenter)
        ct_label_top.setFont(xr_label_font)
        ct_label_top.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        labels_layout.addWidget(xr_label_top)
        labels_layout.addWidget(ct_label_top)
        labels_row.setLayout(labels_layout)
        labels_row.setStyleSheet("background: transparent; border: none;")

        viewer_layout.addWidget(labels_row)
        viewer_layout.addWidget(self.image_viewer, 1)  # Stretch factor 1 to take available space

        viewer_container.setLayout(viewer_layout)
        viewer_container.setStyleSheet("background: transparent; border: none;")

        content_layout.addWidget(viewer_container, 1)  # Images take most space

        content_widget.setLayout(content_layout)
        content_widget.setStyleSheet("background-color: #101622; border: none;")

        # Bottom Action Bar
        bottom_bar = QWidget()
        bottom_layout = QVBoxLayout()
        bottom_layout.setContentsMargins(16, 12, 16, 16)
        bottom_layout.setSpacing(16)

        # Difficulty Rating
        rating_container = QWidget()
        rating_layout = QVBoxLayout()
        rating_layout.setSpacing(8)
        rating_layout.setAlignment(Qt.AlignCenter)

        difficulty_label = QLabel("Difficulty")
        difficulty_label.setAlignment(Qt.AlignCenter)
        difficulty_font = QFont("Manrope", 12, QFont.Medium)
        difficulty_label.setFont(difficulty_font)
        difficulty_label.setStyleSheet("color: #9ca3af; background: transparent; border: none;")

        self.rating_widget = StarRatingWidget()
        self.rating_widget.rating_changed.connect(self.on_rating_changed)

        rating_layout.addWidget(difficulty_label)
        rating_layout.addWidget(self.rating_widget)
        rating_container.setLayout(rating_layout)
        rating_container.setStyleSheet("background: transparent; border: none;")

        # Navigation Buttons
        buttons_container = QWidget()
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(12)

        # Clear ROI button
        self.clear_roi_btn = QPushButton("Clear ROI")
        self.clear_roi_btn.clicked.connect(self.clear_roi)
        button_font = QFont("Manrope", 14, QFont.DemiBold)
        self.clear_roi_btn.setFont(button_font)
        self.clear_roi_btn.setMinimumHeight(48)
        self.clear_roi_btn.setStyleSheet("""
            QPushButton {
                background-color: #3f3f46;
                color: #e5e7eb;
                border: none;
                border-radius: 12px;
                padding: 12px 16px;
            }
            QPushButton:hover {
                background-color: #52525b;
            }
            QPushButton:pressed {
                background-color: #27272a;
            }
        """)

        # Skip button
        self.skip_btn = QPushButton("Skip")
        self.skip_btn.clicked.connect(self.go_next)
        self.skip_btn.setFont(button_font)
        self.skip_btn.setMinimumHeight(48)
        self.skip_btn.setStyleSheet("""
            QPushButton {
                background-color: #3f3f46;
                color: #e5e7eb;
                border: none;
                border-radius: 12px;
                padding: 12px 16px;
            }
            QPushButton:hover {
                background-color: #52525b;
            }
            QPushButton:pressed {
                background-color: #27272a;
            }
        """)

        # Next Case button
        self.next_btn = QPushButton("Next Case")
        self.next_btn.clicked.connect(self.go_next)
        self.next_btn.setFont(button_font)
        self.next_btn.setMinimumHeight(48)
        self.next_btn.setEnabled(False)
        self.next_btn.setStyleSheet("""
            QPushButton {
                background-color: #135bec;
                color: #ffffff;
                border: none;
                border-radius: 12px;
                padding: 12px 16px;
            }
            QPushButton:hover {
                background-color: #0d47b8;
            }
            QPushButton:pressed {
                background-color: #0a3a9a;
            }
            QPushButton:disabled {
                background-color: #3f3f46;
                color: #71717a;
            }
        """)

        buttons_layout.addWidget(self.clear_roi_btn)
        buttons_layout.addWidget(self.skip_btn)
        buttons_layout.addWidget(self.next_btn)
        buttons_container.setLayout(buttons_layout)
        buttons_container.setStyleSheet("background: transparent; border: none;")

        bottom_layout.addWidget(rating_container)
        bottom_layout.addWidget(buttons_container)

        bottom_bar.setLayout(bottom_layout)
        bottom_bar.setStyleSheet("""
            QWidget {
                background-color: #101622;
                border-top: 1px solid rgba(255, 255, 255, 0.1);
            }
        """)

        # Add all to main layout
        main_layout.addWidget(top_bar)
        main_layout.addWidget(content_widget, 1)  # Content takes remaining space
        main_layout.addWidget(bottom_bar)

        self.setLayout(main_layout)

        # Overall window style
        self.setStyleSheet("""
            QWidget {
                background-color: #101622;
                font-family: 'Manrope', sans-serif;
            }
        """)

    def select_folder(self):
        """Open dialog to select dataset folder"""
        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Dataset Folder",
            "",
            QFileDialog.ShowDirsOnly
        )

        if folder:
            self.load_dataset(folder)

    def load_dataset(self, folder_path: str):
        """Load dataset from folder"""
        try:
            pairs = self.data_manager.scan_dataset_folder(folder_path)

            if not pairs:
                message_box.warning(self, "No Images", "No matching XR/CT pairs found in this folder.")
                return

            logger.info(f"Loaded dataset: {len(pairs)} pairs found")
            self.current_index = 0
            self.update_progress()
            self.load_current_pair()

            self.next_btn.setEnabled(True)
            self.skip_btn.setEnabled(True)

            logger.info(f"Dataset ready: {len(pairs)} pairs")

        except Exception as e:
            logger.error(f"Error loading dataset: {e}")
            message_box.critical(self, "Error", f"Failed to load dataset:\n{e}")

    def load_current_pair(self):
        """Load current image pair"""
        if not self.data_manager.image_pairs:
            return

        if self.current_index < 0 or self.current_index >= len(self.data_manager.image_pairs):
            return

        self.current_pair = self.data_manager.image_pairs[self.current_index]

        # Load images
        xr_pixmap = self.image_loader.load_image(self.current_pair.xr_path)
        ct_pixmap = self.image_loader.load_image(self.current_pair.ct_path)

        if not xr_pixmap or not ct_pixmap:
            message_box.warning(self, "Error", "Failed to load images")
            return

        # Display images
        self.image_viewer.set_images(xr_pixmap, ct_pixmap)

        # Load existing annotation if available
        if self.current_pair.has_annotation:
            annotation = self.data_manager.load_annotation(self.current_pair.pair_id)
            if annotation:
                self.current_annotation = annotation
                self.image_viewer.get_roi_drawer().set_roi(annotation.roi)
                self.rating_widget.set_rating(annotation.difficulty)
                logger.info(f"Loaded existing annotation (Difficulty: {annotation.difficulty})")
            else:
                self.current_annotation = None
                self.image_viewer.get_roi_drawer().clear_roi()
                self.rating_widget.set_rating(0)
                logger.info("Ready to annotate")
        else:
            self.current_annotation = None
            self.image_viewer.get_roi_drawer().clear_roi()
            self.rating_widget.set_rating(0)
            logger.info("Ready to annotate")

        self.update_progress()

    def on_roi_changed(self, roi_dict: dict):
        """Handle ROI change"""
        logger.debug("ROI updated (not saved yet)")

    def on_rating_changed(self, rating: int):
        """Handle rating change"""
        logger.debug(f"Difficulty set to {rating} stars (not saved yet)")

    def clear_roi(self):
        """Clear current ROI"""
        self.image_viewer.get_roi_drawer().clear_roi()
        self.rating_widget.set_rating(0)
        logger.info("ROI cleared")

    def go_previous(self):
        """Go to previous image pair"""
        if self.current_index > 0:
            self.save_current_annotation()
            self.current_index -= 1
            self.load_current_pair()

    def go_next(self):
        """Go to next image pair"""
        if self.current_index < len(self.data_manager.image_pairs) - 1:
            self.save_current_annotation()
            self.current_index += 1
            self.load_current_pair()
        else:
            # Last image
            self.save_current_annotation()
            message_box.information(self, "Complete", "You've reached the last image!")

    def save_current_annotation(self):
        """Save current annotation if valid"""
        if not self.current_pair:
            return

        roi = self.image_viewer.get_roi_drawer().get_roi()
        rating = self.rating_widget.get_rating()

        if not roi or rating == 0:
            # No annotation to save
            return

        try:
            # Get image size for mask creation
            img_size = self.image_loader.get_image_size(self.current_pair.xr_path)
            if not img_size:
                return

            # Create mask path
            mask_path = os.path.join(
                self.data_manager.masks_dir,
                f"nodulemask_{self.current_pair.pair_id}.png"
            )

            # Save mask
            self.roi_manager.save_mask(roi, (img_size[1], img_size[0]), mask_path)

            # Create annotation
            annotation = Annotation(
                pair_id=self.current_pair.pair_id,
                roi=roi,
                difficulty=rating,
                xr_filename=os.path.basename(self.current_pair.xr_path),
                ct_filename=os.path.basename(self.current_pair.ct_path),
                mask_filename=os.path.basename(mask_path),
                mask_path=mask_path
            )

            # Save annotation
            self.data_manager.save_annotation(annotation)

            logger.info(f"✓ Saved annotation for pair {self.current_pair.pair_id}")

        except Exception as e:
            logger.error(f"Error saving annotation: {e}")
            message_box.warning(self, "Save Error", f"Failed to save annotation:\n{e}")

    def update_progress(self):
        """Update progress label"""
        if self.data_manager.image_pairs:
            total = len(self.data_manager.image_pairs)
            current = self.current_index + 1
            self.progress_label.setText(f"Case {current} of {total}")
        else:
            self.progress_label.setText("Case 0 of 0")

    def on_back_clicked(self):
        """Handle back button click"""
        logger.info("Back button clicked in labeling window")
        self.save_current_annotation()
        self.back_clicked.emit()

    def closeEvent(self, event):
        """Handle window close - save current annotation"""
        self.save_current_annotation()
        event.accept()
