"""Folder selection screen for labeling mode"""

import os
import logging
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QFileDialog, QSpacerItem, QSizePolicy)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

logger = logging.getLogger(__name__)


class FolderSelector(QWidget):
    """Folder selection screen for choosing dataset directory"""

    folder_selected = pyqtSignal(str)  # Signal emitted when Continue is clicked
    back_clicked = pyqtSignal()  # Signal emitted when back button is clicked

    def __init__(self):
        super().__init__()
        self.selected_folder = None
        self.init_ui()
        self.setWindowTitle("Select Folder - Labeling")
        self.resize(600, 800)

    def init_ui(self):
        """Initialize UI components"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Top App Bar
        top_bar = QWidget()
        top_bar_layout = QHBoxLayout()
        top_bar_layout.setContentsMargins(16, 16, 16, 16)

        # Back button
        back_btn = QPushButton("←")
        back_btn.setFixedSize(48, 48)
        back_btn.clicked.connect(self.on_back_clicked)
        back_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                color: #ffffff;
                font-size: 24px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.1);
                border-radius: 24px;
            }
        """)

        # Title
        title = QLabel("Select Folder")
        title.setAlignment(Qt.AlignCenter)
        title_font = QFont("Manrope", 18, QFont.Bold)
        title.setFont(title_font)
        title.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        # Spacer to center title (back button takes space on left)
        spacer = QWidget()
        spacer.setFixedSize(48, 48)

        top_bar_layout.addWidget(back_btn)
        top_bar_layout.addStretch()
        top_bar_layout.addWidget(title)
        top_bar_layout.addStretch()
        top_bar_layout.addWidget(spacer)

        top_bar.setLayout(top_bar_layout)
        top_bar.setStyleSheet("background-color: #101622;")

        # Main content area
        content_widget = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(16, 16, 16, 16)
        content_layout.setSpacing(0)

        # Top spacer
        content_layout.addSpacerItem(QSpacerItem(20, 60, QSizePolicy.Minimum, QSizePolicy.Fixed))

        # Centered content
        center_container = QWidget()
        center_layout = QVBoxLayout()
        center_layout.setAlignment(Qt.AlignCenter)
        center_layout.setSpacing(32)

        # Folder icon
        icon_container = QWidget()
        icon_container.setFixedSize(96, 96)
        icon_layout = QVBoxLayout()
        icon_layout.setContentsMargins(0, 0, 0, 0)
        icon_layout.setAlignment(Qt.AlignCenter)

        icon_label = QLabel("📁")
        icon_label.setAlignment(Qt.AlignCenter)
        icon_font = QFont("Segoe UI Emoji", 48)
        icon_label.setFont(icon_font)
        icon_label.setStyleSheet("background: transparent; border: none;")

        icon_layout.addWidget(icon_label)
        icon_container.setLayout(icon_layout)
        icon_container.setStyleSheet("""
            QWidget {
                background-color: rgba(19, 91, 236, 0.2);
                border-radius: 12px;
                border: none;
            }
        """)

        # Text content
        text_container = QWidget()
        text_layout = QVBoxLayout()
        text_layout.setSpacing(8)
        text_layout.setAlignment(Qt.AlignCenter)

        heading = QLabel("Choose Your Scan Directory")
        heading.setAlignment(Qt.AlignCenter)
        heading_font = QFont("Manrope", 20, QFont.Bold)
        heading.setFont(heading_font)
        heading.setStyleSheet("color: #ffffff; background: transparent; border: none;")

        description = QLabel("Tap below to select the folder on your device\ncontaining the imaging files you wish to label.")
        description.setAlignment(Qt.AlignCenter)
        description.setWordWrap(True)
        desc_font = QFont("Manrope", 13)
        description.setFont(desc_font)
        description.setStyleSheet("color: #94a3b8; background: transparent; border: none;")

        text_layout.addWidget(heading)
        text_layout.addWidget(description)
        text_container.setLayout(text_layout)
        text_container.setStyleSheet("background: transparent; border: none;")

        # Select folder button
        self.select_btn = QPushButton("Select Folder")
        self.select_btn.setMinimumHeight(48)
        self.select_btn.setMaximumWidth(480)
        self.select_btn.clicked.connect(self.on_select_folder)
        select_font = QFont("Manrope", 14, QFont.Bold)
        self.select_btn.setFont(select_font)
        self.select_btn.setStyleSheet("""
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

        center_layout.addWidget(icon_container, 0, Qt.AlignCenter)
        center_layout.addWidget(text_container)
        center_layout.addWidget(self.select_btn, 0, Qt.AlignCenter)

        center_container.setLayout(center_layout)
        center_container.setStyleSheet("background: transparent; border: none;")

        content_layout.addWidget(center_container)

        # Bottom spacer to push content to center-top
        content_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # Bottom section
        bottom_container = QWidget()
        bottom_layout = QVBoxLayout()
        bottom_layout.setSpacing(16)
        bottom_layout.setContentsMargins(0, 0, 0, 0)

        # Selected folder display
        folder_display = QWidget()
        folder_display_layout = QHBoxLayout()
        folder_display_layout.setContentsMargins(16, 12, 16, 12)
        folder_display_layout.setSpacing(16)

        folder_icon = QLabel("📂")
        folder_icon_font = QFont("Segoe UI Emoji", 20)
        folder_icon.setFont(folder_icon_font)
        folder_icon.setStyleSheet("background: transparent; border: none;")

        self.folder_path_label = QLabel("No folder selected")
        folder_path_font = QFont("Manrope", 12)
        self.folder_path_label.setFont(folder_path_font)
        self.folder_path_label.setStyleSheet("color: #94a3b8; background: transparent; border: none;")

        folder_display_layout.addWidget(folder_icon)
        folder_display_layout.addWidget(self.folder_path_label, 1)
        folder_display.setLayout(folder_display_layout)
        folder_display.setStyleSheet("""
            QWidget {
                background-color: rgba(255, 255, 255, 0.05);
                border-radius: 8px;
                border: none;
            }
        """)

        # Continue button
        self.continue_btn = QPushButton("Continue")
        self.continue_btn.setMinimumHeight(48)
        self.continue_btn.clicked.connect(self.on_continue)
        self.continue_btn.setEnabled(False)
        continue_font = QFont("Manrope", 14, QFont.Bold)
        self.continue_btn.setFont(continue_font)
        self.continue_btn.setStyleSheet("""
            QPushButton {
                background-color: #3f3f46;
                color: #71717a;
                border: none;
                border-radius: 8px;
                padding: 12px 20px;
            }
            QPushButton:enabled {
                background-color: #135bec;
                color: #ffffff;
            }
            QPushButton:enabled:hover {
                background-color: #0d47b8;
            }
            QPushButton:enabled:pressed {
                background-color: #0a3a9a;
            }
        """)

        bottom_layout.addWidget(folder_display)
        bottom_layout.addWidget(self.continue_btn)
        bottom_container.setLayout(bottom_layout)
        bottom_container.setStyleSheet("background: transparent; border: none;")

        content_layout.addWidget(bottom_container)

        content_widget.setLayout(content_layout)
        content_widget.setStyleSheet("background-color: #101622;")

        # Add to main layout
        main_layout.addWidget(top_bar)
        main_layout.addWidget(content_widget, 1)

        self.setLayout(main_layout)

        # Overall window style
        self.setStyleSheet("""
            QWidget {
                background-color: #101622;
                font-family: 'Manrope', sans-serif;
            }
        """)

    def on_select_folder(self):
        """Handle select folder button click"""
        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Dataset Folder",
            "",
            QFileDialog.ShowDirsOnly
        )

        if folder:
            self.selected_folder = folder
            # Truncate path if too long
            display_path = folder
            if len(display_path) > 50:
                display_path = "..." + display_path[-47:]

            self.folder_path_label.setText(display_path)
            self.folder_path_label.setStyleSheet("color: #ffffff; background: transparent; border: none;")
            self.continue_btn.setEnabled(True)
            logger.info(f"Selected folder: {folder}")

    def on_continue(self):
        """Handle continue button click"""
        if self.selected_folder:
            logger.info(f"Continuing with folder: {self.selected_folder}")
            self.folder_selected.emit(self.selected_folder)

    def on_back_clicked(self):
        """Handle back button click"""
        logger.info("Back button clicked")
        self.back_clicked.emit()
