# Aufgabe 3.7 - Programm zum Löschen von Restaurants.
# - Benutzer gibt einen Namen (oder Teil davon) ein -> Pflicht, mind. 2 Zeichen
# - keine Treffer -> Meldung
# - mind. 1 Treffer -> anzeigen wie viele, nachfragen, erst dann löschen

import sys, os, re
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client, RESTAURANT_DB
from restaurant_search import restaurant_text

def name_fragen():
    while True:
        wert = input("Name (oder Teil des Namens): ").strip()
        if len(wert) >= 2:
            return wert
        print("  -> Pflichtfeld mit mindestens 2 Zeichen.")

def main():
    col = get_client()[RESTAURANT_DB]["restaurants"]

    print("=== Restaurant(s) löschen ===\n")
    name = name_fragen()
    abfrage = {"name": {"$regex": re.escape(name), "$options": "i"}}

    treffer = list(col.find(abfrage).limit(100))
    anzahl = col.count_documents(abfrage)

    if anzahl == 0:
        print('\nKeine Restaurants gefunden, die "' + name + '" enthalten.')
        return

    print("\n" + str(anzahl) + " Restaurant(s) gefunden:\n")
    for doc in treffer[:20]:
        print(" - " + restaurant_text(doc))
    if anzahl > 20:
        print("   ... und " + str(anzahl - 20) + " weitere")

    antwort = input("\nSollen diese " + str(anzahl)
                    + " Restaurant(s) wirklich gelöscht werden? (ja/nein): ").strip().lower()
    if antwort not in ["ja", "j", "yes", "y"]:
        print("Abgebrochen - es wurde nichts gelöscht.")
        return

    ergebnis = col.delete_many(abfrage)
    print(str(ergebnis.deleted_count) + " Restaurant(s) gelöscht.")

main()
