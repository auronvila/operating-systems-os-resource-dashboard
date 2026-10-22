"""CPU teammate: implement CPU measurement in this file."""

from chart import UsageChart


class CpuPanel(UsageChart):
    def __init__(self, parent=None):
        super().__init__("CPU Usage", "#38bdf8", parent)
        # TODO: Import psutil and establish a CPU measurement baseline here.

    def refresh(self):
        """Called once per second by the shared dashboard timer."""
        # TODO: Read CPU usage without blocking the GUI.
        # TODO: Pass the percentage to self.add_sample(percentage).
        pass
