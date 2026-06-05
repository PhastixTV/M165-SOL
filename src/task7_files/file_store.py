# Aufgabe 7.1 - eine Datei mit GridFS speichern und wiederherstellen.
# Basiert auf dem Beispiel /m165/software/files.
# Am Schluss schauen wir uns noch die Collections an, die GridFS dabei anlegt
# (die Beobachtungen dazu stehen in der Datei Antworten.md im Hauptordner).
#
# GridFS speichert eine Datei in zwei Collections:
#   fs.files  - ein Dokument pro Datei mit den Metadaten
#   fs.chunks - die Datei in Stücke aufgeteilt; jedes Stück zeigt mit files_id
#               auf das passende fs.files-Dokument
#
# Aufruf: python src/task7_files/file_store.py [pfad-zur-datei]
#         (ohne Pfad wird eine Beispiel-Datei erstellt)

import sys, os
import gridfs
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client

DOWNLOAD_ORDNER = os.path.join(os.path.dirname(__file__), "downloads")

def datei_speichern(fs, pfad):
    f = open(pfad, "rb")
    file_id = fs.put(f, filename=os.path.basename(pfad))
    f.close()
    print("Datei gespeichert (file_id=" + str(file_id) + ")")
    return file_id

def datei_wiederherstellen(fs, file_id):
    daten = fs.get(file_id)
    if not os.path.exists(DOWNLOAD_ORDNER):
        os.makedirs(DOWNLOAD_ORDNER)
    ziel = os.path.join(DOWNLOAD_ORDNER, daten.filename)
    f = open(ziel, "wb")
    f.write(daten.read())
    f.close()
    print("Datei wiederhergestellt:", ziel)

def collections_anschauen(db, file_id):
    print("\n--- Beobachtung der Collections ---")
    print("Collections in der DB 'files':", db.list_collection_names())

    files_doc = db["fs.files"].find_one({"_id": file_id})
    print("\nfs.files Dokument (Metadaten):")
    for key in files_doc:
        print("  " + key + ": " + str(files_doc[key]))

    chunks = list(db["fs.chunks"].find({"files_id": file_id}, {"data": 0}))
    print("\nfs.chunks:", len(chunks), "Stück(e) gehören zu dieser Datei.")
    if len(chunks) > 0:
        print("  Beispiel-Chunk: files_id=" + str(chunks[0]["files_id"])
              + "  n(Reihenfolge)=" + str(chunks[0]["n"]))
        rohdaten = db["fs.chunks"].find_one({"files_id": file_id})["data"]
        print("  Typ der Rohdaten (Feld 'data'): " + type(rohdaten).__name__
              + " (binär, " + str(len(rohdaten)) + " Bytes)")

def main():
    db = get_client()["files"]
    fs = gridfs.GridFS(db)

    if len(sys.argv) > 1:
        pfad = sys.argv[1]
    else:
        pfad = os.path.join(os.path.dirname(__file__), "sample.txt")
        f = open(pfad, "w", encoding="utf-8")
        f.write("Hallo M165! Das ist eine Beispiel-Datei für GridFS.\n" * 50)
        f.close()
        print("Keine Datei angegeben - verwende Beispiel-Datei:", pfad)

    file_id = datei_speichern(fs, pfad)
    datei_wiederherstellen(fs, file_id)
    collections_anschauen(db, file_id)

main()
