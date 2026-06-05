# Aufgabe 3.1 - Alle Stadtbezirke (boroughs) ausgeben, aber nicht doppelt.
# Mit distinct() bekommt man jeden Wert nur einmal.

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client, RESTAURANT_DB

def main():
    col = get_client()[RESTAURANT_DB]["restaurants"]

    bezirke = []
    for b in col.distinct("borough"):
        if b and b != "Missing":
            bezirke.append(b)
    bezirke.sort()

    print("Stadtbezirke (Boroughs):")
    for b in bezirke:
        print(" -", b)
    print("\nAnzahl verschiedene Boroughs:", len(bezirke))

main()
