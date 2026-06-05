# Aufgabe 5.1 - Klasse Power.
# Speichert eine Momentaufnahme der Auslastung:
#   cpu_percent, ram_total, ram_used, timestamp
#
# Wichtig: der Zeitstempel und die Messung von CPU und RAM
# werden nur dann selber erstellt, wenn dem Konstruktor KEINE Werte übergeben werden.

from datetime import datetime
import psutil

class Power:
    def __init__(self, cpu_percent=None, ram_total=None, ram_used=None,
                 timestamp=None, _id=None):
        if _id is not None:
            self._id = _id

        if cpu_percent is None and ram_total is None and ram_used is None:
            mem = psutil.virtual_memory()
            self.cpu_percent = psutil.cpu_percent(interval=1)
            self.ram_total = mem.total
            self.ram_used = mem.used
            self.timestamp = datetime.now()
        else:
            self.cpu_percent = cpu_percent
            self.ram_total = ram_total
            self.ram_used = ram_used
            if timestamp is None:
                self.timestamp = datetime.now()
            else:
                self.timestamp = timestamp

    def to_dict(self):
        daten = {
            "cpu_percent": self.cpu_percent,
            "ram_total": self.ram_total,
            "ram_used": self.ram_used,
            "timestamp": self.timestamp
        }
        if hasattr(self, "_id"):
            daten["_id"] = self._id
        return daten

    def ram_used_prozent(self):
        if self.ram_total:
            return self.ram_used / self.ram_total * 100
        return 0

    def __str__(self):
        gb = 1024 * 1024 * 1024
        return ("cpu=" + str(self.cpu_percent) + "%, ram="
                + str(round(self.ram_used / gb, 1)) + "/"
                + str(round(self.ram_total / gb, 1)) + " GB, "
                + self.timestamp.strftime("%H:%M:%S"))

if __name__ == "__main__":
    print("Selber gemessen :", Power())
    print("Werte übergeben:", Power(cpu_percent=12.5, ram_total=16 * 1024**3,
                                     ram_used=8 * 1024**3))
