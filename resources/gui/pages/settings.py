
from PySide6.QtWidgets import (
    QLabel,
    QVBoxLayout,
    QWidget,
)


class SettingsPage(QWidget):
    """Display the application settings page."""

    def __init__(self) -> None:
        """Initialize the settings page."""
        super().__init__()

        # Create the main layout.
        layout = QVBoxLayout(self)

        # Page title and description.
        title = QLabel("تنظیمات")
        title.setObjectName("pageTitle")

        description = QLabel("تنظیمات برنامه در این قسمت قرار می‌گیرد.")

        # Add widgets to the layout.
        layout.addWidget(title)
        layout.addWidget(description)
        layout.addStretch()
