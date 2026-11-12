"""Collect running processes and update the process table."""

import psutil
from PySide6 import QtWidgets


class ProcessesPanel(QtWidgets.QWidget):
    COLUMNS = ("PID", "Name", "User", "Status", "CPU (%)", "RAM (MiB)")

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QtWidgets.QVBoxLayout(self)
        heading = QtWidgets.QLabel("Running Processes")
        heading.setObjectName("processHeading")
        layout.addWidget(heading)

        self.status_label = QtWidgets.QLabel("Waiting for process data...")
        self.status_label.setObjectName("processStatus")
        layout.addWidget(self.status_label)

        self.table = QtWidgets.QTableWidget(0, len(self.COLUMNS), self)
        self.table.setHorizontalHeaderLabels(self.COLUMNS)

        self.table.setEditTriggers(
            QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers
        )
        self.table.setSelectionBehavior(
            QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows
        )
        self.table.setAlternatingRowColors(True)
        self.table.setSortingEnabled(False)
        self.table.verticalHeader().hide()

        self.table.horizontalHeader().setSectionResizeMode(
            QtWidgets.QHeaderView.ResizeMode.Stretch
        )
        layout.addWidget(self.table)

    def refresh(self):
        """Called once per second by the shared dashboard timer."""
        processes = []

        for proc in psutil.process_iter():
            try:
                with proc.oneshot():
                    pid = proc.pid
                    name = proc.name()
                    user = proc.username()
                    status = proc.status()
                    cpu = proc.cpu_percent(interval=None)
                    ram = proc.memory_info().rss / (1024 * 1024)

                processes.append((pid, name, user, status, cpu, ram))

            except (
                    psutil.NoSuchProcess,
                    psutil.AccessDenied,
                    psutil.ZombieProcess,
            ):
                continue

        # Show processes with the highest CPU usage first.
        processes.sort(key=lambda process: process[4], reverse=True)

        self.table.setUpdatesEnabled(False)

        try:
            self.table.setRowCount(len(processes))

            for row, (pid, name, user, status, cpu, ram) in enumerate(processes):
                values = (
                    str(pid),
                    name,
                    user,
                    status,
                    f"{cpu:.1f}",
                    f"{ram:.1f}",
                )

                for col, value in enumerate(values):
                    item = self.table.item(row, col)

                    if item is None:
                        item = QtWidgets.QTableWidgetItem(value)
                        self.table.setItem(row, col, item)
                    else:
                        item.setText(value)
        finally:
            self.table.setUpdatesEnabled(True)

        self.status_label.setText(
            f"Running Processes: {len(processes)}"
        )
