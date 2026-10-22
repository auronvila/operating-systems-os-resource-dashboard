"""Processes teammate: implement process collection and table updates here."""

from PySide6 import QtWidgets


class ProcessesPanel(QtWidgets.QWidget):
    COLUMNS = ("PID", "Name", "User", "Status", "CPU (%)", "RAM (MiB)")

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QtWidgets.QVBoxLayout(self)
        layout.addWidget(QtWidgets.QLabel("Running Processes"))
        self.status_label = QtWidgets.QLabel("Waiting for implementation")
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
        self.table.verticalHeader().hide()
        self.table.horizontalHeader().setSectionResizeMode(
            QtWidgets.QHeaderView.ResizeMode.Stretch
        )
        layout.addWidget(self.table)

    def refresh(self):
        """Called once per second by the shared dashboard timer."""
        # TODO: Import psutil and collect the processes running on the computer.
        # TODO: Handle processes that exit or deny access during collection.
        # TODO: Fill self.table and update self.status_label with a process count.
        pass
