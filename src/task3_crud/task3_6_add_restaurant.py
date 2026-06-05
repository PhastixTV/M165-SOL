# Aufgabe 3.6 - Programm zum Hinzufügen eines Restaurants.
# Eingaben mit Prüfung:
#   Name, Borough, Cuisine, Strasse -> Pflicht, mindestens 2 Zeichen
#   Hausnummer -> optional
#   Postleitzahl -> Pflicht, genau 5 Zeichen

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client, RESTAURANT_DB

def frage(text, pflicht=True, min_länge=0, genaue_länge=None):
    while True:
        wert = input(text + ": ").strip()

        if wert == "":
            if pflicht:
                print("  -> Pflichtfeld, bitte ausfüllen.")
                continue
            return wert

        if genaue_länge is not None and len(wert) != genaue_länge:
            print("  -> Muss genau " + str(genaue_länge) + " Zeichen lang sein.")
            continue
        if len(wert) < min_länge:
            print("  -> Muss mindestens " + str(min_länge) + " Zeichen lang sein.")
            continue
        return wert

def main():
    col = get_client()[RESTAURANT_DB]["restaurants"]

    print("=== Neues Restaurant erfassen ===\n")
    name = frage("Name", True, 2)
    borough = frage("Borough", True, 2)
    cuisine = frage("Cuisine", True, 2)
    hausnummer = frage("Hausnummer", False)
    strasse = frage("Strasse", True, 2)
    plz = frage("Postleitzahl", True, genaue_länge=5)

    restaurant = {
        "name": name,
        "borough": borough,
        "cuisine": cuisine,
        "address": {
            "building": hausnummer,
            "street": strasse,
            "zipcode": plz,
            "coord": []
        },
        "grades": []
    }

    ergebnis = col.insert_one(restaurant)
    print("\nRestaurant '" + name + "' gespeichert (id=" + str(ergebnis.inserted_id) + ").")

main()
