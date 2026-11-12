"""Shared window and refresh schedule for the four independent features."""

from PySide6 import QtCore, QtWidgets

from cpu import CpuPanel
from disk import DiskPanel
from processes import ProcessesPanel
from ram import RamPanel


class DashboardWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setObjectName("dashboardWindow")
        self.setWindowTitle("System Monitor")
        self.resize(1200, 760)

        # Peach & Lilac: ana pencere, kartlar ve işlem tablosu.
        self.setStyleSheet("""
            QMainWindow#dashboardWindow, QWidget#dashboardCentral {
                background-color: #FFF1E8;
            }
            QWidget#usageCard, QWidget#processCard {
                background-color: #F7E9FB;
                border: 1px solid #E5CFE9;
                border-radius: 14px;
            }
            QLabel#metricValue {
                color: #6B3F6B;
                background-color: #F4D9EF;
                border-radius: 8px;
                padding: 7px;
                font-size: 23px;
                font-weight: bold;
            }
            QLabel#processHeading {
                color: #6B3F6B;
                font-size: 18px;
                font-weight: bold;
            }
            QLabel#processStatus {
                color: #8B668B;
                font-size: 12px;
            }
            QTableWidget {
                background-color: #FFFAF7;
                alternate-background-color: #FFF0EA;
                color: #6B3F6B;
                gridline-color: #EEDFE9;
                border: 1px solid #E6CFE4;
                border-radius: 8px;
                selection-background-color: #EBD4F5;
                selection-color: #6B3F6B;
            }
            QHeaderView::section {
                background-color: #F2CDE6;
                color: #6B3F6B;
                font-weight: bold;
                border: none;
                padding: 8px;
            }
            QTableCornerButton::section {
                background-color: #F2CDE6;
                border: none;
            }
        """)

        central = QtWidgets.QWidget(self)
        central.setObjectName("dashboardCentral")
        self.setCentralWidget(central)
        layout = QtWidgets.QVBoxLayout(central)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(14)

        self.cpu_panel = CpuPanel()
        self.ram_panel = RamPanel()
        self.disk_panel = DiskPanel()
        self.processes_panel = ProcessesPanel()

        charts = QtWidgets.QHBoxLayout()
        charts.setSpacing(14)
        charts.addWidget(self.cpu_panel, 1)
        charts.addWidget(self.ram_panel, 1)
        charts.addWidget(self.disk_panel, 1)
        layout.addLayout(charts, 1)
        layout.addWidget(self.processes_panel, 1)

        self.timer = QtCore.QTimer(self)
        for panel in (
            self.cpu_panel,
            self.ram_panel,
            self.disk_panel,
            self.processes_panel,
        ):
            self.timer.timeout.connect(panel.refresh)
        self.timer.start(1000)
