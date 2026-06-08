from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QListWidget,
    QStackedWidget
)

from app.ui.dashboard_page import (
    DashboardPage
)

from app.ui.hardware_page import (
    HardwarePage
)


class MainWindow(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "Linux Monitor Pro"
        )

        self.resize(1400, 900)

        self.setup_ui()

        self.apply_theme()

    def setup_ui(self):

        central = QWidget()

        self.setCentralWidget(central)

        layout = QHBoxLayout()

        central.setLayout(layout)

        self.sidebar = QListWidget()

        self.sidebar.addItem(
            "Dashboard"
        )

        self.sidebar.addItem(
            "Hardware"
        )

        self.sidebar.setFixedWidth(220)

        self.stack = QStackedWidget()

        self.dashboard_page = (
            DashboardPage()
        )

        self.hardware_page = (
            HardwarePage()
        )

        self.stack.addWidget(
            self.dashboard_page
        )

        self.stack.addWidget(
            self.hardware_page
        )

        layout.addWidget(
            self.sidebar
        )

        layout.addWidget(
            self.stack
        )

        self.sidebar.currentRowChanged.connect(
            self.stack.setCurrentIndex
        )

        self.sidebar.setCurrentRow(0)

    def apply_theme(self):

        self.setStyleSheet("""

            QMainWindow
            {
                background:#1E1E2F;
            }

            QWidget
            {
                background:#1E1E2F;
                color:white;
            }

            QListWidget
            {
                background:#282A36;
                color:white;
                border:none;
                font-size:14px;
            }

            QListWidget::item
            {
                padding:12px;
            }

            QListWidget::item:selected
            {
                background:#44475A;
                border-left:4px solid #50FA7B;
            }

        """)
