import sys
import time
from collections import deque

import psutil
import pyqtgraph as pg
from PySide6 import QtCore, QtWidgets


class CpuWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("CPU Monitor")
        self.resize(700, 400)
        self.memory_values = deque(maxlen=60)

        self.times = deque(maxlen=60)
        self.values = deque(maxlen=60)
        self.started_at = time.monotonic()

        # Create the chart.
        self.graph = pg.PlotWidget()
        self.graph.setTitle("CPU Usage")
        self.graph.setLabel("left", "Usage", units="%")
        self.graph.setLabel("bottom", "Elapsed time", units="s")
        self.graph.setYRange(0, 100, padding=0)
        self.graph.showGrid(x=True, y=True, alpha=0.3)

        self.memory_graph = pg.PlotWidget()
        self.memory_graph.setTitle("RAM Usage")
        self.memory_graph.setLabel("left", "Usage", units="%")
        self.memory_graph.setLabel("bottom", "Elapsed time", units="s")
        self.memory_graph.setYRange(0, 100, padding=0)
        self.memory_graph.showGrid(x=True, y=True, alpha=0.3)

        self.memory_curve = self.memory_graph.plot(
            pen=pg.mkPen("#34d399", width=2)
        )

        # Create one line. We update its data later.
        self.curve = self.graph.plot(
            pen=pg.mkPen("#38bdf8", width=2)
        )

        layout = QtWidgets.QVBoxLayout(self)
        layout.addWidget(self.graph)
        layout.addWidget(self.memory_graph)

        # Establish the CPU measurement baseline.
        psutil.cpu_percent(interval=None)

        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self.update_graph)
        self.timer.start(1000)  # Milliseconds.

    @QtCore.Slot()
    def update_graph(self):
        cpu = psutil.cpu_percent(interval=None)
        elapsed = time.monotonic() - self.started_at
        memory = psutil.virtual_memory().percent

        self.times.append(elapsed)
        self.values.append(cpu)

        self.memory_values.append(memory)
        times = list(self.times)

        self.curve.setData(list(self.times), list(self.values))
        self.memory_curve.setData(times, list(self.memory_values))


if __name__ == "__main__":
    app = QtWidgets.QApplication([])

    window = CpuWidget()
    window.show()

    sys.exit(app.exec())
