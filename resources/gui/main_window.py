
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QMainWindow,
    QStackedWidget,
    QWidget,
)
from PySide6.QtGui import QFontDatabase

from resources.gui.pages import SettingsPage, DashboardPage, ReportsPage
from resources.gui.components import Sidebar
from resources.config import STYLES_DIR, FONTS_DIR

import sys


class Application:
    """Manage the application lifecycle and main window."""

    def __init__(self) -> None:
        """Initialize the application and its main window."""
        # Initialize the Qt application and main window.
        self.app = QApplication(sys.argv)

        # Load the application stylesheet.
        stylesheet_path = STYLES_DIR / "light.qss"
        self.app.setStyleSheet(stylesheet_path.read_text(encoding="utf-8"))

        # Register the application font.
        font_path = FONTS_DIR / 'B Lotus Bold_0.ttf'
        QFontDatabase.addApplicationFont(str(font_path))

        self.window = MainWindow()

    def run(self) -> int:
        """Show the main window and start the event loop."""
        # Display the main window and start the event loop.
        self.window.show()
        return self.app.exec()


class MainWindow(QMainWindow):
    """Define the main application window and its UI."""

    def __init__(self) -> None:
        """Initialize the main window."""
        super().__init__()

        self.setWindowTitle("Reyhan Automation")
        self.setGeometry(60, 40, 1200, 750)
        self.setMinimumSize(1000, 700)

        self.setup_ui()
        self.setup_connections()
        self.load_pages()

    def setup_ui(self) -> None:
        """Create and arrange the main UI components."""
        # Main container
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Sidebar
        self.sidebar = Sidebar()
        main_layout.addWidget(self.sidebar)

        # Content area
        self.content = QStackedWidget()
        self.content.setObjectName("content")

        main_layout.addWidget(self.content, 1)

    def load_pages(self) -> None:
        """Add application pages to the stacked widget."""
        self.content.addWidget(DashboardPage())
        self.content.addWidget(SettingsPage())
        self.content.addWidget(ReportsPage())

    def setup_connections(self) -> None:
        """Connect UI signals to their corresponding actions."""
        self.sidebar.button_group.idClicked.connect(self.content.setCurrentIndex)
