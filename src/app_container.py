"""Main application container with seamless view transitions"""

import os
import logging
from PyQt5.QtWidgets import QMainWindow, QStackedWidget
from PyQt5.QtCore import Qt

from .welcome_screen import WelcomeScreen
from .main_window import MainWindow
from .labeling.folder_selector import FolderSelector
from .labeling.labeling_window import LabelingWindow
from .game.game_instructions import GameInstructions
from .game.game_window import GameWindow
from .game.progress_window import ProgressWindow

logger = logging.getLogger(__name__)


class AppContainer(QMainWindow):
    """Container for all app views with seamless transitions"""

    def __init__(self, data_dir: str):
        super().__init__()
        self.data_dir = data_dir

        # Create stacked widget to hold all views
        self.stacked_widget = QStackedWidget(self)
        self.setCentralWidget(self.stacked_widget)

        # Initialize all views with proper parenting
        self.welcome_screen = WelcomeScreen(self)
        self.mode_selection = MainWindow(data_dir)
        self.folder_selector = FolderSelector()
        self.labeling_window = LabelingWindow(data_dir)
        self.game_instructions = GameInstructions()
        self.progress_window = ProgressWindow(data_dir)
        self.game_window = None  # Created on demand

        # Ensure widgets don't show as separate windows
        self.welcome_screen.setWindowFlags(Qt.Widget)
        self.mode_selection.setWindowFlags(Qt.Widget)
        self.folder_selector.setWindowFlags(Qt.Widget)
        self.labeling_window.setWindowFlags(Qt.Widget)
        self.game_instructions.setWindowFlags(Qt.Widget)
        self.progress_window.setWindowFlags(Qt.Widget)

        # Add views to stack
        self.stacked_widget.addWidget(self.welcome_screen)  # Index 0
        self.stacked_widget.addWidget(self.mode_selection)  # Index 1
        self.stacked_widget.addWidget(self.folder_selector)  # Index 2
        self.stacked_widget.addWidget(self.labeling_window)  # Index 3
        self.stacked_widget.addWidget(self.game_instructions)  # Index 4
        self.stacked_widget.addWidget(self.progress_window)  # Index 5

        # Connect signals
        self.setup_connections()

        # Set window properties
        self.setWindowTitle("NodulePro")
        self.resize(800, 900)

        # Apply dark theme
        self.setStyleSheet("""
            QMainWindow {
                background-color: #101622;
            }
        """)

        # Start with welcome screen
        self.show_welcome()

    def setup_connections(self):
        """Connect all navigation signals"""
        # Welcome screen -> Mode selection
        self.welcome_screen.get_started.connect(self.show_mode_selection)

        # Mode selection signals
        self.mode_selection.labeling_mode_requested.connect(self.show_folder_selector)
        self.mode_selection.game_mode_requested.connect(self.show_game_instructions)
        self.mode_selection.progress_requested.connect(self.show_progress_window)

        # Folder selector
        self.folder_selector.folder_selected.connect(self.on_folder_selected)
        self.folder_selector.back_clicked.connect(self.show_mode_selection)

        # Labeling window
        self.labeling_window.back_clicked.connect(self.show_mode_selection)

        # Game instructions
        self.game_instructions.start_game.connect(self.on_start_game)
        self.game_instructions.back_clicked.connect(self.show_mode_selection)

        # Progress window
        self.progress_window.back_clicked.connect(self.show_mode_selection)

    def show_welcome(self):
        """Show welcome screen"""
        logger.info("Showing welcome screen")
        self.stacked_widget.setCurrentWidget(self.welcome_screen)
        self.setWindowTitle("Welcome to NodulePro")

    def show_mode_selection(self):
        """Show mode selection screen"""
        logger.info("Showing mode selection")
        self.stacked_widget.setCurrentWidget(self.mode_selection)
        self.setWindowTitle("NodulePro - Select Your Mode")

    def show_folder_selector(self):
        """Show folder selector for labeling mode"""
        logger.info("Showing folder selector")
        self.stacked_widget.setCurrentWidget(self.folder_selector)
        self.setWindowTitle("NodulePro - Select Dataset Folder")

    def on_folder_selected(self, folder_path: str):
        """Handle folder selection"""
        logger.info(f"Folder selected: {folder_path}")

        # Load dataset into labeling window
        self.labeling_window.load_dataset(folder_path)

        # Show labeling window
        self.stacked_widget.setCurrentWidget(self.labeling_window)
        self.setWindowTitle("NodulePro - Labeling Mode")

    def show_game_instructions(self):
        """Show game instructions"""
        logger.info("Showing game instructions")
        self.stacked_widget.setCurrentWidget(self.game_instructions)
        self.setWindowTitle("NodulePro - Game Instructions")

    def show_progress_window(self):
        """Show progress/history window"""
        logger.info("Showing progress window")
        self.progress_window.load_session_data()  # Refresh data
        self.stacked_widget.setCurrentWidget(self.progress_window)
        self.setWindowTitle("NodulePro - Your Progress")

    def on_start_game(self):
        """Start the game"""
        logger.info("Starting game")

        # Create new game window (fresh session each time)
        if self.game_window:
            # Remove old game window from stack if it exists
            self.stacked_widget.removeWidget(self.game_window)
            self.game_window.deleteLater()

        # Create new game window
        self.game_window = GameWindow(self.data_dir)

        # Ensure it doesn't show as a separate window
        self.game_window.setWindowFlags(Qt.Widget)

        # Override show/hide methods
        self.game_window.hide = lambda: None
        self.game_window.show = lambda: None
        self.game_window.raise_ = lambda: None
        self.game_window.activateWindow = lambda: None

        self.stacked_widget.addWidget(self.game_window)

        # Connect back button signal
        self.game_window.back_clicked.connect(self.show_mode_selection)

        # Connect close event to return to mode selection
        original_close = self.game_window.closeEvent
        def close_handler(event):
            original_close(event)
            self.show_mode_selection()
        self.game_window.closeEvent = close_handler

        # Show game window
        self.stacked_widget.setCurrentWidget(self.game_window)
        self.setWindowTitle("NodulePro - Game Mode")
