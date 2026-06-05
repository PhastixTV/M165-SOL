# Aufgabe 5.4 - ein zweites Programm, das die Power-Daten als Graph anzeigt.
# Es liest die Logs aus der DB und zeichnet CPU und RAM (in Prozent) über die Zeit
# mit matplotlib.

import sys, os
import matplotlib.pyplot as plt
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client
from power import Power

POWER_DB = "power_statistics"
POWER_COL = "logs"

def logs_laden(col):
    liste = []
    for doc in col.find({}).sort("timestamp", 1).limit(10000):
        liste.append(Power(**doc))
    return liste

def main():
    col = get_client()[POWER_DB][POWER_COL]
    powers = logs_laden(col)

    if len(powers) == 0:
        print("Keine Logs vorhanden. Bitte zuerst power_logger.py laufen lassen.")
        return

    zeiten = []
    cpu = []
    ram = []
    for p in powers:
        zeiten.append(p.timestamp)
        cpu.append(p.cpu_percent)
        ram.append(p.ram_used_prozent())

    plt.figure(figsize=(10, 5))
    plt.plot(zeiten, cpu, label="CPU %", color="red")
    plt.plot(zeiten, ram, label="RAM % (verwendet)", color="blue")

    plt.title("Power-Statistik (" + str(len(powers)) + " Messungen)")
    plt.xlabel("Zeit")
    plt.ylabel("Auslastung in %")
    plt.ylim(0, 100)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    pfad = os.path.join(os.path.dirname(__file__), "power_plot.png")
    plt.savefig(pfad)
    print("Graph gespeichert:", pfad)
    plt.show()

main()
