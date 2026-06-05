# Einmaliges Setup der MongoDB für dieses Projekt.
# 1. den Restaurant-Dump (db_restaurants.zip) entpacken und mit mongorestore importieren
#    (nur wenn die Collections noch nicht da sind)
# 2. den 2dsphere-Index auf address.coord anlegen (braucht es für Aufgabe 3.3)
#
# Voraussetzung: MongoDB läuft und mongorestore ist installiert (MongoDB Database Tools)
# Aufruf: python scripts/setup_db.py

import sys, os, shutil, zipfile, subprocess
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))
from common.db import get_client, get_connection_string, RESTAURANT_DB

HAUPT_ORDNER = os.path.join(os.path.dirname(__file__), "..")
ZIP_PFAD = os.path.join(HAUPT_ORDNER, "db_restaurants.zip")
DUMP_ORDNER = os.path.join(HAUPT_ORDNER, "_dump")

def dump_importieren():
    client = get_client()
    vorhanden = client[RESTAURANT_DB].list_collection_names()
    if "restaurants" in vorhanden and "neighborhoods" in vorhanden:
        print("Restaurant-Daten sind schon da - Import wird übersprungen.")
        return

    if not os.path.exists(ZIP_PFAD):
        print("FEHLER: db_restaurants.zip nicht gefunden. Bitte ins Hauptverzeichnis legen.")
        return

    print("Entpacke db_restaurants.zip ...")
    if os.path.exists(DUMP_ORDNER):
        shutil.rmtree(DUMP_ORDNER)
    with zipfile.ZipFile(ZIP_PFAD) as zf:
        zf.extractall(DUMP_ORDNER)

    if shutil.which("mongorestore") is None:
        print("FEHLER: 'mongorestore' nicht gefunden (MongoDB Database Tools nötig).")
        return

    print("Importiere die Daten mit mongorestore ...")
    subprocess.run([
        "mongorestore",
        "--uri=" + get_connection_string(),
        "--db=" + RESTAURANT_DB,
        os.path.join(DUMP_ORDNER, "db_restaurants")
    ], check=True)
    print("Import fertig.")

def index_anlegen():
    db = get_client()[RESTAURANT_DB]
    db.restaurants.create_index([("address.coord", "2dsphere")])
    print("2dsphere-Index auf 'address.coord' angelegt.")

def main():
    dump_importieren()
    index_anlegen()
    db = get_client()[RESTAURANT_DB]
    print("\nFertig. restaurants=" + str(db.restaurants.count_documents({}))
          + ", neighborhoods=" + str(db.neighborhoods.count_documents({})))

main()
