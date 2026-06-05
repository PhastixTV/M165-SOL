# Power-Logger.
# Jede Sekunde wird die Auslastung von CPU und RAM in der DB gespeichert.
# Es sollen nie mehr als 10000 Logs vorhanden sein - wenn es mehr werden,
# werden die ältesten gelöscht, bis wieder 10000 da sind.
#
# Beenden mit Strg+C.

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client
from power import Power

POWER_DB = "power_statistics"
POWER_COL = "logs"
MAX_LOGS = 10000

def speichern(col, power):
    col.insert_one(power.to_dict())

def limit_prüfen(col):
    anzahl = col.count_documents({})
    zuviel = anzahl - MAX_LOGS
    if zuviel <= 0:
        return 0

    ids = []
    for doc in col.find({}, {"_id": 1}).sort("timestamp", 1).limit(zuviel):
        ids.append(doc["_id"])

    ergebnis = col.delete_many({"_id": {"$in": ids}})
    return ergebnis.deleted_count

def main():
    col = get_client()[POWER_DB][POWER_COL]
    print("Logge CPU/RAM jede Sekunde nach", POWER_DB + "." + POWER_COL)
    print("(maximal", MAX_LOGS, "Logs, älteste werden automatisch gelöscht)")
    print("Beenden mit Strg+C.\n")

    while True:
        power = Power()
        speichern(col, power)
        gelöscht = limit_prüfen(col)

        total = col.count_documents({})
        text = "gespeichert: " + str(power) + "  | Logs total: " + str(total)
        if gelöscht > 0:
            text = text + "  (" + str(gelöscht) + " alte gelöscht)"
        print(text)

try:
    main()
except KeyboardInterrupt:
    print("\nLogger beendet.")
