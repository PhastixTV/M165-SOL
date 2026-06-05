# Aufgabe 3.4 - Programm zum Suchen von Restaurants.
# - man kann nach Name und Küche suchen
# - leere Felder werden ignoriert
# - Teiltreffer reichen (z.B. "Steak")

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client, RESTAURANT_DB
from restaurant_search import restaurants_suchen, restaurant_text

def main():
    col = get_client()[RESTAURANT_DB]["restaurants"]

    print("=== Restaurant-Suche ===")
    print("(Felder leer lassen, um sie zu ignorieren)\n")
    name = input("Name: ").strip()
    cuisine = input("Küche (cuisine): ").strip()

    if name == "" and cuisine == "":
        print("\nBitte mindestens ein Suchkriterium eingeben.")
        return

    treffer = restaurants_suchen(col, name, cuisine)
    print("\n" + str(len(treffer)) + " Treffer:\n")
    for doc in treffer:
        print(" - " + restaurant_text(doc))

main()
