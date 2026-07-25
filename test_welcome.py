"""Test welcome screen with image"""

import sys
import os
from PyQt5.QtWidgets import QApplication

sys.path.insert(0, os.path.dirname(__file__))

from src.welcome_screen import WelcomeScreen

def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')

    welcome = WelcomeScreen()
    welcome.show()

    print("Welcome screen displayed. Check if image is visible.")
    print(f"Image path: {os.path.join(os.path.dirname(__file__), 'welcome.png')}")

    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
