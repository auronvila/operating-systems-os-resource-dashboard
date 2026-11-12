import platform
import psutil
from chart import UsageChart


class DiskPanel(UsageChart):
    def __init__(self, parent=None):
        super().__init__("Disk Space Used", "#FFC889", parent)
        
        # İşletim sistemine göre izlenecek disk yolunu dinamik olarak belirle
        if platform.system() == "Windows":
            self.disk_path = "C:\\"
        else:
            # macOS ve Linux için kök dizin (root)
            self.disk_path = "/"

    def refresh(self):
        """Called once per second by the shared dashboard timer."""
        try:
            disk_usage = psutil.disk_usage(self.disk_path)
            percentage = disk_usage.percent
            self.add_sample(percentage)
        except (OSError, ValueError):
            pass