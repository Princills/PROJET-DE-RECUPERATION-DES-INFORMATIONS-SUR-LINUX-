from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QGridLayout,
    QFrame
)

from PyQt6.QtCore import QTimer

import psutil


class DashboardPage(QWidget):

    def __init__(self):
        super().__init__()

        self.setup_ui()

        self.timer = QTimer()
        self.timer.timeout.connect(
            self.update_dashboard
        )
        self.timer.start(1000)

    def create_card(self, title):

        frame = QFrame()

        frame.setStyleSheet("""
            QFrame {
                background-color: #282A36;
                border-radius: 10px;
                padding: 10px;
            }
        """)

        layout = QVBoxLayout()

        title_label = QLabel(title)

        title_label.setStyleSheet("""
            color:white;
            font-size:14px;
            font-weight:bold;
        """)

        value_label = QLabel("0")

        value_label.setStyleSheet("""
            color:#50FA7B;
            font-size:24px;
            font-weight:bold;
        """)

        layout.addWidget(title_label)
        layout.addWidget(value_label)

        frame.setLayout(layout)

        return frame, value_label

    def setup_ui(self):

        main_layout = QVBoxLayout()

        title = QLabel(
            "Linux Monitoring Dashboard"
        )

        title.setStyleSheet("""
            color:white;
            font-size:24px;
            font-weight:bold;
        """)

        main_layout.addWidget(title)

        grid = QGridLayout()

        self.cpu_card, self.cpu_value = (
            self.create_card("CPU Usage")
        )

        self.ram_card, self.ram_value = (
            self.create_card("RAM Usage")
        )

        self.disk_card, self.disk_value = (
            self.create_card("Disk Usage")
        )

        self.proc_card, self.proc_value = (
            self.create_card("Processes")
        )

        grid.addWidget(self.cpu_card, 0, 0)
        grid.addWidget(self.ram_card, 0, 1)
        grid.addWidget(self.disk_card, 1, 0)
        grid.addWidget(self.proc_card, 1, 1)

        main_layout.addLayout(grid)

        self.setLayout(main_layout)

        self.update_dashboard()

    def update_dashboard(self):

        cpu = psutil.cpu_percent()

        ram = psutil.virtual_memory().percent

        disk = psutil.disk_usage("/").percent

        proc = len(psutil.pids())

        self.cpu_value.setText(f"{cpu}%")

        self.ram_value.setText(f"{ram}%")

        self.disk_value.setText(f"{disk}%")

        self.proc_value.setText(str(proc))
