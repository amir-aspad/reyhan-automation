from PySide6.QtWidgets import QMainWindow, QLabel
from PySide6.QtCore import Qt


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self):
        super().__init__()

        # Configure the main window properties.
        self.setWindowTitle("Reyhan Automation")
        self.setGeometry(100, 100, 1200, 600)