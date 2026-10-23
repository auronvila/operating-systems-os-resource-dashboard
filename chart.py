"""Shared chart presentation; system measurements belong in feature files."""

import time
from collections import deque

import pyqtgraph as pg
from PySide6 import QtWidgets


class UsageChart(QtWidgets.QWidget):
    def __init__(self, title, color, parent=None):
        super().__init__(parent)
        self.started_at = time.monotonic()
        self.times = deque(maxlen=60)
        self.values = deque(maxlen=60)

        self.status_label = QtWidgets.QLabel("Waiting for implementation")
        self.graph = pg.PlotWidget()
        self.graph.setBackground("#0a192f")  # Koyu lacivert arka plan
        self.graph.setTitle(title)
        self.graph.setLabel("left", "Usage", units="%")
        self.graph.setLabel("bottom", "Elapsed time", units="s")
        self.graph.setYRange(0, 100, padding=0)
        self.graph.showGrid(x=True, y=True, alpha=0.3)
        self.curve = self.graph.plot(pen=pg.mkPen(color, width=2))

        layout = QtWidgets.QVBoxLayout(self)
        layout.addWidget(self.status_label)
        layout.addWidget(self.graph)

    def add_sample(self, percentage):
        """Display a percentage from 0 to 100, keeping the last 60 samples."""
        self.times.append(time.monotonic() - self.started_at)
        self.values.append(percentage)
        self.status_label.setText(f"{percentage:.1f}%")
        self.curve.setData(list(self.times), list(self.values))
