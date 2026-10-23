
"""Disk teammate: implement storage usage measurement in this file."""

import psutil
from chart import UsageChart


class DiskPanel(UsageChart):
    def __init__(self, parent=None):
        super().__init__("Disk Space Used", "#fbbf24", parent)
        # Monitor the C: drive on Windows.
        self.disk_path = "C:\\"

    def refresh(self):
        """Called once per second by the shared dashboard timer."""
        try:
            disk_usage = psutil.disk_usage(self.disk_path)
            percentage = disk_usage.percent
            self.add_sample(percentage)
        except (OSError, ValueError):
            pass
