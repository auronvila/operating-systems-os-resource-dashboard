"""RAM teammate: implement memory measurement in this file."""

#from chart import UsageChart


#class RamPanel(UsageChart):
    #def __init__(self, parent=None):
       # super().__init__("RAM Usage", "#C7A4F3", parent)

   # def refresh(self):
        #"""Called once per second by the shared dashboard timer."""
        # TODO: Import psutil and read the system RAM usage percentage.
        # TODO: Pass the percentage to self.add_sample(percentage).
       # pass


import psutil
from chart import UsageChart


class RamPanel(UsageChart):
    def __init__(self, parent=None):
        super().__init__("RAM Usage", "#C7A4F3", parent)

    def refresh(self):
        """Called once per second by the shared dashboard timer."""
        mem = psutil.virtual_memory()

        # GB Hesaplaması
        gb_divider = 1024 ** 3
        used_gb = mem.used / gb_divider
        total_gb = mem.total / gb_divider

        # 1. Edge Case (Uç Durum) UX Geliştirmesi: RAM %85'i geçerse çizgi rengini canlı güncelle
        if mem.percent > 85.0:
            self.curve.setPen(color="#ef4444", width=2)  # Kritik seviye: Kırmızı
        else:
            self.curve.setPen(color="#34d399", width=2)  # Normal seviye: Yeşil

        # Yüzdeyi grafiğe veri olarak ekle
        self.add_sample(mem.percent)

        # 2. Outputs and Metrics (Terminal Loglama)
        log_message = f"[RAM METRICS] Kullanım: %{mem.percent} | {used_gb:.1f} GB / {total_gb:.1f} GB"
        print(log_message)

