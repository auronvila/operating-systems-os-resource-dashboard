"""RAM teammate: implement memory measurement in this file."""

#from chart import UsageChart


#class RamPanel(UsageChart):
    #def __init__(self, parent=None):
       # super().__init__("RAM Usage", "#34d399", parent)

   # def refresh(self):
        #"""Called once per second by the shared dashboard timer."""
        # TODO: Import psutil and read the system RAM usage percentage.
        # TODO: Pass the percentage to self.add_sample(percentage).
       # pass


import psutil
from chart import UsageChart


class RamPanel(UsageChart):
    def __init__(self, parent=None):
        super().__init__("RAM Usage", "#34d399", parent)

    def refresh(self):
        """Called once per second by the shared dashboard timer."""
        # Sistem RAM kullanım yüzdesini al
        ram_percentage = psutil.virtual_memory().percent

        # Yüzdeyi grafiğe veri olarak ekle
        self.add_sample(ram_percentage)
