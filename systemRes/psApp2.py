import tkinter as tk
from tkinter import ttk
import psutil
import time
import threading

class SystemMonitor(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("System Monitor")
        self.geometry("400x300")
        self.resizable(False, False)

        # Labels
        self.cpu_label = ttk.Label(self, text="CPU Usage: ", font=("Arial", 12))
        self.cpu_label.pack(pady=5)

        self.ram_label = ttk.Label(self, text="RAM Usage: ", font=("Arial", 12))
        self.ram_label.pack(pady=5)

        self.disk_label = ttk.Label(self, text="Disk Usage: ", font=("Arial", 12))
        self.disk_label.pack(pady=5)

        self.net_label = ttk.Label(self, text="Network: ", font=("Arial", 12))
        self.net_label.pack(pady=5)

        # Progress Bars
        self.cpu_bar = ttk.Progressbar(self, length=300, maximum=100)
        self.cpu_bar.pack(pady=5)

        self.ram_bar = ttk.Progressbar(self, length=300, maximum=100)
        self.ram_bar.pack(pady=5)

        self.disk_bar = ttk.Progressbar(self, length=300, maximum=100)
        self.disk_bar.pack(pady=5)

        # Start Update Thread
        threading.Thread(target=self.update_loop, daemon=True).start()

    def update_loop(self):
        """Continuously update system stats every second"""
        prev_sent = psutil.net_io_counters().bytes_sent
        prev_recv = psutil.net_io_counters().bytes_recv

        while True:
            # CPU
            cpu = psutil.cpu_percent(interval=1)
            self.cpu_label.config(text=f"CPU Usage: {cpu}%")
            self.cpu_bar['value'] = cpu

            # RAM
            ram = psutil.virtual_memory().percent
            self.ram_label.config(text=f"RAM Usage: {ram}%")
            self.ram_bar['value'] = ram

            # Disk
            disk = psutil.disk_usage('/').percent
            self.disk_label.config(text=f"Disk Usage: {disk}%")
            self.disk_bar['value'] = disk

            # Network Speed
            net = psutil.net_io_counters()
            sent = net.bytes_sent
            recv = net.bytes_recv

            upload_speed = (sent - prev_sent) / 1024  # KB/s
            download_speed = (recv - prev_recv) / 1024  # KB/s

            prev_sent, prev_recv = sent, recv

            self.net_label.config(
                text=f"Network: ↑ {upload_speed:.1f} KB/s  ↓ {download_speed:.1f} KB/s"
            )

            time.sleep(1)


if __name__ == "__main__":
    app = SystemMonitor()
    app.mainloop()