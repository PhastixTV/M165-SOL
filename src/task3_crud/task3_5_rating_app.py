# Aufgabe 3.5 - die Such-App erweitern: ein Restaurant bewerten.
# - zuerst wird gesucht (wie im Such-Programm)
# - bei mehreren Treffern kann man eines auswählen, die _id wird gemerkt
# - die Bewertung wird mit dem aktuellen Datum gespeichert (in der grades-Liste)

import sys, os
from datetime import datetime
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client, RESTAURANT_DB
from restaurant_search import restaurants_suchen, restaurant_text

def note_aus_score(score):
    if score <= 13:
        return "A"
    if score <= 27:
        return "B"
    return "C"

def restaurant_auswählen(treffer):
    if len(treffer) == 0:
        return None
    if len(treffer) == 1:
        return treffer[0]

    print("\n" + str(len(treffer)) + " Treffer - bitte auswählen:\n")
    nr = 1
    for doc in treffer:
        print(" " + str(nr) + ". " + restaurant_text(doc))
        nr = nr + 1

    while True:
        wahl = input("\nNummer (oder 'q' zum Abbrechen): ").strip()
        if wahl == "q":
            return None
        if wahl.isdigit() and 1 <= int(wahl) <= len(treffer):
            return treffer[int(wahl) - 1]
        print("Ungültige Auswahl.")

def main():
    col = get_client()[RESTAURANT_DB]["restaurants"]

    print("=== Restaurant suchen und bewerten ===")
    print("(Felder leer lassen, um sie zu ignorieren)\n")
    name = input("Name: ").strip()
    cuisine = input("Küche (cuisine): ").strip()

    treffer = restaurants_suchen(col, name, cuisine)
    if len(treffer) == 0:
        print("\nKeine Restaurants gefunden.")
        return

    restaurant = restaurant_auswählen(treffer)
    if restaurant is None:
        print("Abgebrochen.")
        return

    restaurant_id = restaurant["_id"]
    print("\nGewählt: " + restaurant["name"] + " (id=" + str(restaurant_id) + ")")

    eingabe = input("Bewertung (score, kleiner = besser): ").strip()
    if not eingabe.lstrip("-").isdigit():
        print("Ungültiger Score.")
        return
    score = int(eingabe)

    neue_bewertung = {
        "date": datetime.now(),
        "grade": note_aus_score(score),
        "score": score
    }
    col.update_one({"_id": restaurant_id}, {"$push": {"grades": neue_bewertung}})
    print("Bewertung gespeichert (mit aktuellem Datum).")

    neu = col.find_one({"_id": restaurant_id})
    print("Letzte Bewertung jetzt:", neu["grades"][-1])

main()
