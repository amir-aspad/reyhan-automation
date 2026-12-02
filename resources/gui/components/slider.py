
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QButtonGroup,
    QFrame,
    QLabel,
    QPushButton,
    QVBoxLayout,
)


class Sidebar(QFrame):
    """Create the application sidebar and navigation menu."""

    def __init__(self) -> None:
        """Initialize the sidebar and its components."""
        super().__init__()

        self.setObjectName("sidebar")
        self.setFixedWidth(250)

        # Set up the sidebar layout.
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(8, 20, 8, 20)
        self.layout.setSpacing(10)

        # Configure exclusive button selection.
        self.button_group = QButtonGroup(self)
        self.button_group.setExclusive(True)

        self.buttons = []

        self.create_buttons()

    def create_buttons(self) -> None:
        """Create the sidebar title and navigation buttons."""
        # Create the sidebar title.
        title = QLabel("Reyhan\nAutomation")
        title.setObjectName("logoTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.layout.addWidget(title)
        self.layout.addSpacing(25)

        # Define navigation menu items.
        menu_items = [
            "داشبورد",
            "تنظیمات",
            "گزارش‌ها",
        ]

        # Create and register navigation buttons.
        for index, item in enumerate(menu_items):
            button = QPushButton(item)

            button.setCheckable(True)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setFixedHeight(48)

            self.button_group.addButton(button, index)
            self.buttons.append(button)

            self.layout.addWidget(button)

        # Select the first navigation button by default.
        self.buttons[0].setChecked(True)

        self.layout.addStretch()
