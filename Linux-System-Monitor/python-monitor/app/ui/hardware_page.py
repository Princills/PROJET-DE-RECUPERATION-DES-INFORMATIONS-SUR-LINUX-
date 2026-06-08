from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit
)

from PyQt6.QtCore import QTimer

from app.core.hardware import HardwareInfo


class HardwarePage(QWidget):

    def __init__(self):
        super().__init__()

        self.setup_ui()

        self.timer = QTimer()

        self.timer.timeout.connect(
            self.load_data
        )

        self.timer.start(3000)

    def setup_ui(self):

        layout = QVBoxLayout()

        title = QLabel(
            "Hardware Information"
        )

        title.setStyleSheet("""
            color:white;
            font-size:24px;
            font-weight:bold;
        """)

        layout.addWidget(title)

        self.text = QTextEdit()

        self.text.setReadOnly(True)

        self.text.setStyleSheet("""
            background:#282A36;
            color:white;
            font-size:12px;
        """)

        layout.addWidget(self.text)

        self.setLayout(layout)

        self.load_data()

    def load_data(self):

        cpu = HardwareInfo.cpu()

        memory = HardwareInfo.memory()

        disks = HardwareInfo.disks()

        battery = HardwareInfo.battery()

        content = ""

        content += "===== CPU =====\n\n"

        for key, value in cpu.items():

            content += f"{key}: {value}\n"

        content += "\n"

        content += "===== MEMORY =====\n\n"

        for key, value in memory.items():

            content += f"{key}: {value}\n"

        content += "\n"

        content += "===== DISKS =====\n\n"

        for disk in disks:

            content += (
                f"Device : "
                f"{disk['device']}\n"
            )

            content += (
                f"Mount : "
                f"{disk['mountpoint']}\n"
            )

            content += (
                f"Filesystem : "
                f"{disk['filesystem']}\n"
            )

            content += (
                f"Total : "
                f"{disk['total']} GB\n"
            )

            content += (
                f"Used : "
                f"{disk['used']} GB\n"
            )

            content += (
                f"Free : "
                f"{disk['free']} GB\n"
            )

            content += (
                f"Usage : "
                f"{disk['percent']}%\n"
            )

            content += "\n"

        content += "===== BATTERY =====\n\n"

        if battery:

            for key, value in battery.items():

                content += (
                    f"{key}: {value}\n"
                )

        else:

            content += (
                "Battery not detected\n"
            )

        self.text.setPlainText(content)
