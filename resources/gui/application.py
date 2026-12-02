from PySide6.QtWidgets import QApplication
from resources.gui.base import MainWindow


class Application:
    """Manage the application lifecycle and main window."""

    def __init__(self):
        # Initialize the Qt application and main window.
        self.app = QApplication([])
        self.window = MainWindow()

    def run(self) -> int:
        # Display the main window and start the event loop.
        self.window.show()
        return self.app.exec()