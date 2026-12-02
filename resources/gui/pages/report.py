
from PySide6.QtWidgets import (
    QLabel,
    QVBoxLayout,
    QWidget,
)


class ReportsPage(QWidget):
    """Display the application reports page."""

    def __init__(self) -> None:
        """Initialize the reports page."""
        super().__init__()

        # Create the main layout.
        layout = QVBoxLayout(self)

        # Page title and description.
        title = QLabel("گزارش‌ها")
        title.setObjectName("pageTitle")

        description = QLabel("گزارش‌های برنامه در این قسمت نمایش داده می‌شوند.")

        # Add widgets to the layout.
        layout.addWidget(title)
        layout.addWidget(description)
        layout.addStretch()
