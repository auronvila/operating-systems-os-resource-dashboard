"""CPU teammate: implement CPU measurement in this file."""

import psutil
from chart import UsageChart

class CpuPanel(UsageChart):
    def __init__(self, parent=None):
        super().__init__("CPU Usage", "#FF9F8A", parent)
        # TODO: Import psutil and establish a CPU measurement baseline here.
        # Baseline oluşturmak için ilk çağrıyı interval=None ile yapıyoruz.
        psutil.cpu_percent(interval=None)

    def refresh(self):
        """Called once per second by the shared dashboard timer."""
        # TODO: Read CPU usage without blocking the GUI.
        percentage = psutil.cpu_percent(interval=None)
        
        # TODO: Pass the percentage to self.add_sample(percentage).
        self.add_sample(percentage)