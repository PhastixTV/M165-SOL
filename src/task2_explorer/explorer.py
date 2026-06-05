# Aufgabe 2 - Explorer für Datenbanken, Collections und Dokumente.
# Man wählt zuerst eine Datenbank, dann eine Collection, dann ein Dokument
# und sieht am Schluss dessen Inhalt. Danach beginnt alles von vorne.

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client

VERSTECKT = ["admin", "config", "local"]

def taste_drücken():
    print("\nPress any button to return")
    try:
        import msvcrt
        msvcrt.getch()
    except ImportError:
        input()

def liste_ausgeben(titel, einträge):
    print(titel)
    for e in einträge:
        print(" -", e)

def datenbank_wählen(client):
    while True:
        namen = []
        for n in client.list_database_names():
            if n not in VERSTECKT:
                namen.append(n)

        if len(namen) == 0:
            print("No Database")
            taste_drücken()
            return None

        print()
        liste_ausgeben("Databases", namen)
        wahl = input("\nSelect Database: ").strip()

        if wahl in namen:
            return wahl
        print('Die Datenbank "' + wahl + '" gibt es nicht. Bitte nochmal.')

def collection_wählen(client, db_name):
    db = client[db_name]
    while True:
        namen = db.list_collection_names()

        if len(namen) == 0:
            print("\n" + db_name + "\n")
            print("No Collection")
            taste_drücken()
            return None

        print("\n" + db_name + "\n")
        liste_ausgeben("Collections", sorted(namen))
        wahl = input("\nSelect Collection: ").strip()

        if wahl in namen:
            return wahl
        print('Die Collection "' + wahl + '" gibt es nicht. Bitte nochmal.')

def dokument_wählen(client, db_name, col_name):
    col = client[db_name][col_name]
    while True:
        ids = []
        for d in col.find({}, {"_id": 1}).limit(20):
            ids.append(str(d["_id"]))

        if len(ids) == 0:
            print("\n" + db_name + "." + col_name + "\n")
            print("No Document")
            taste_drücken()
            return None

        print("\n" + db_name + "." + col_name + "\n")
        liste_ausgeben("Documents", ids)
        wahl = input("\nSelect Document: ").strip()

        if wahl in ids:
            return wahl
        print('Das Dokument "' + wahl + '" gibt es nicht. Bitte nochmal.')

def dokument_anzeigen(client, db_name, col_name, doc_id):
    col = client[db_name][col_name]

    from bson import ObjectId
    doc = None
    if ObjectId.is_valid(doc_id):
        doc = col.find_one({"_id": ObjectId(doc_id)})
    if doc is None:
        doc = col.find_one({"_id": doc_id})

    print("\n" + db_name + "." + col_name + "." + doc_id + "\n")
    if not doc:
        print("No Content")
    else:
        for key in doc:
            if key == "_id":
                continue
            print(key + ": " + str(doc[key]))
    taste_drücken()

def main():
    client = get_client()

    while True:
        db_name = datenbank_wählen(client)
        if db_name is None:
            continue

        col_name = collection_wählen(client, db_name)
        if col_name is None:
            continue

        doc_id = dokument_wählen(client, db_name, col_name)
        if doc_id is None:
            continue

        dokument_anzeigen(client, db_name, col_name, doc_id)

try:
    main()
except KeyboardInterrupt:
    print("\nExplorer beendet.")
