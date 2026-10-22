"""Disk teammate: implement storage usage measurement in this file."""

from chart import UsageChart


class DiskPanel(UsageChart):
    def __init__(self, parent=None):
        super().__init__("Disk Space Used", "#fbbf24", parent)
        # TODO: Choose the filesystem/path to monitor on this computer.

    def refresh(self):
        """Called once per second by the shared dashboard timer."""
        # TODO: Import psutil and read the selected filesystem's used-space %.
        # TODO: Pass the percentage to self.add_sample(percentage).
        pass
