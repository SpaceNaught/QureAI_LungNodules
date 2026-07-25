"""Styled message boxes for dark theme"""

from PyQt5.QtWidgets import QMessageBox


def styled_message_box(parent, icon, title, text, buttons=QMessageBox.Ok):
    """
    Create a styled message box matching the app's dark theme

    Args:
        parent: Parent widget
        icon: QMessageBox icon type (Information, Warning, Critical, Question)
        title: Dialog title
        text: Dialog message text
        buttons: Button configuration (default: Ok)

    Returns:
        QMessageBox result
    """
    msg_box = QMessageBox(parent)
    msg_box.setIcon(icon)
    msg_box.setWindowTitle(title)
    msg_box.setText(text)
    msg_box.setStandardButtons(buttons)

    # Apply dark theme styling
    msg_box.setStyleSheet("""
        QMessageBox {
            background-color: #1e293b;
            color: #e5e7eb;
            font-family: 'Manrope', sans-serif;
            font-size: 14px;
        }
        QMessageBox QLabel {
            color: #e5e7eb;
            background: transparent;
            border: none;
        }
        QPushButton {
            background-color: #3f3f46;
            color: #e5e7eb;
            border: none;
            border-radius: 6px;
            padding: 8px 16px;
            min-width: 80px;
            font-weight: 600;
        }
        QPushButton:hover {
            background-color: #52525b;
        }
        QPushButton:pressed {
            background-color: #27272a;
        }
        QPushButton:default {
            background-color: #135bec;
            color: #ffffff;
        }
        QPushButton:default:hover {
            background-color: #0d47b8;
        }
        QPushButton:default:pressed {
            background-color: #0a3a9a;
        }
    """)

    return msg_box.exec_()


def warning(parent, title, text):
    """Show a warning message box"""
    return styled_message_box(parent, QMessageBox.Warning, title, text)


def critical(parent, title, text):
    """Show a critical error message box"""
    return styled_message_box(parent, QMessageBox.Critical, title, text)


def information(parent, title, text):
    """Show an information message box"""
    return styled_message_box(parent, QMessageBox.Information, title, text)


def question(parent, title, text, buttons=QMessageBox.Yes | QMessageBox.No):
    """Show a question message box"""
    return styled_message_box(parent, QMessageBox.Question, title, text, buttons)
