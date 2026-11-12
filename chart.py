"""Shared chart presentation; system measurements belong in feature files."""

import time
from collections import deque

import pyqtgraph as pg
from PySide6 import QtCore, QtWidgets


class UsageChart(QtWidgets.QWidget):
    def __init__(self, title, color, parent=None):
        super().__init__(parent)
        self.setObjectName("usageCard")
        self.setAttribute(QtCore.Qt.WidgetAttribute.WA_StyledBackground, True)
        self.started_at = time.monotonic()
        self.times = deque(maxlen=60)
        self.values = deque(maxlen=60)

        self.status_label = QtWidgets.QLabel("Waiting for implementation")
        self.status_label.setObjectName("metricValue")
        self.status_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        self.graph = pg.PlotWidget()
        self.graph.setBackground("#F7E9FB")
        self.graph.setTitle(title, color="#6B3F6B", size="12pt")
        self.graph.setLabel("left", "Usage", units="%", color="#8B668B")
        self.graph.setLabel("bottom", "Elapsed time", units="s", color="#8B668B")
        self.graph.setYRange(0, 100, padding=0)
        self.graph.showGrid(x=True, y=True, alpha=0.16)
        for axis in ("left", "bottom"):
            self.graph.getAxis(axis).setPen(pg.mkPen("#DCC8DD"))
            self.graph.getAxis(axis).setTextPen(pg.mkPen("#8B668B"))

        fill_color = pg.mkColor(color)
        fill_color.setAlpha(40)
        self.curve = self.graph.plot(
            pen=pg.mkPen(color, width=3),
            fillLevel=0,
            brush=pg.mkBrush(fill_color),
        )

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)
        layout.addWidget(self.status_label)
        layout.addWidget(self.graph)

    def add_sample(self, percentage):
        """Display a percentage from 0 to 100, keeping the last 60 samples."""
        self.times.append(time.monotonic() - self.started_at)
        self.values.append(percentage)
        self.status_label.setText(f"{percentage:.1f}%")
        self.curve.setData(list(self.times), list(self.values))
