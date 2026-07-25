"""
QureAI Lung Nodules Training Program
Main entry point for the application
"""

import sys
import os
import logging
from PyQt5.QtWidgets import QApplication

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from src.app_container import AppContainer


def setup_logging():
    """Configure logging"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('qureai_nodules.log'),
            logging.StreamHandler()
        ]
    )


def main():
    """Main application entry point"""
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    logger.info("Starting QureAI Lung Nodules Training Program")

    # Create Qt application
    app = QApplication(sys.argv)
    app.setApplicationName("QureAI Lung Nodules")

    # Set application style
    app.setStyle('Fusion')

    # Data directory
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    os.makedirs(data_dir, exist_ok=True)

    # Create and show main app container
    app_container = AppContainer(data_dir)
    app_container.show()

    # Run application
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
