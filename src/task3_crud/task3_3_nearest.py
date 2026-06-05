# Aufgabe 3.3 - das Restaurant finden, das geografisch am nächsten beim
# "Le Perigord" liegt.
# Zuerst die Koordinaten von Le Perigord holen, dann mit $near das nächste
# Restaurant suchen (Le Perigord selber wird ausgeschlossen).
# Voraussetzung: 2dsphere-Index auf address.coord (macht scripts/setup_db.py).

import sys, os, math
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client, RESTAURANT_DB

def distanz_meter(a, b):
    lng1 = math.radians(a[0])
    lat1 = math.radians(a[1])
    lng2 = math.radians(b[0])
    lat2 = math.radians(b[1])
    dlng = lng2 - lng1
    dlat = lat2 - lat1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlng / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(h))

def main():
    col = get_client()[RESTAURANT_DB]["restaurants"]

    referenz = col.find_one({"name": "Le Perigord"})
    if referenz is None:
        print("Das Restaurant 'Le Perigord' wurde nicht gefunden.")
        return

    koord = referenz["address"]["coord"]

    nächstes = col.find_one({
        "_id": {"$ne": referenz["_id"]},
        "address.coord": {
            "$near": {
                "$geometry": {"type": "Point", "coordinates": koord}
            }
        }
    })

    if nächstes is None:
        print("Kein weiteres Restaurant gefunden.")
        return

    k2 = nächstes["address"]["coord"]
    print("Referenz :", referenz["name"], "@", koord)
    print("Nächstes:", nächstes["name"], "@", k2)
    adr = nächstes["address"]
    print("          ", adr.get("building", ""), adr.get("street", ""),
          "-", nächstes.get("borough", ""))
    print("Distanz  :", round(distanz_meter(koord, k2), 1), "m")

main()
