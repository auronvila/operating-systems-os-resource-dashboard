"""Shared window and refresh schedule for the four independent features."""

from PySide6 import QtCore, QtWidgets

from cpu import CpuPanel
from disk import DiskPanel
from processes import ProcessesPanel
from ram import RamPanel


class DashboardWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("System Monitor")
        self.resize(1200, 760)

        central = QtWidgets.QWidget(self)
        self.setCentralWidget(central)
        layout = QtWidgets.QVBoxLayout(central)

        self.cpu_panel = CpuPanel()
        self.ram_panel = RamPanel()
        self.disk_panel = DiskPanel()
        self.processes_panel = ProcessesPanel()

        charts = QtWidgets.QHBoxLayout()
        charts.addWidget(self.cpu_panel, 1)
        charts.addWidget(self.ram_panel, 1)
        charts.addWidget(self.disk_panel, 1)
        layout.addLayout(charts, 1)
        layout.addWidget(self.processes_panel, 1)

        # Each teammate implements refresh() in their own feature file.
        self.timer = QtCore.QTimer(self)
        for panel in (
            self.cpu_panel,
            self.ram_panel,
            self.disk_panel,
            self.processes_panel,
        ):
            self.timer.timeout.connect(panel.refresh)
        self.timer.start(1000)
