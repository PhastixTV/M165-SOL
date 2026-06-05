# Fotoalbum mit GridFS.
# Jedes Bild bekommt als Metadaten, zu welchem Album es gehört. Das speichern wir
# im "metadata"-Feld von GridFS. So kann man neue Fotos in ein beliebiges Album
# legen und die Fotos eines Albums wieder herunterladen.

import sys, os
import gridfs
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client

DOWNLOAD_ORDNER = os.path.join(os.path.dirname(__file__), "album_downloads")

class Fotoalbum:
    def __init__(self, db):
        self.db = db
        self.fs = gridfs.GridFS(db)

    def foto_hinzufügen(self, album, bild_pfad):
        f = open(bild_pfad, "rb")
        file_id = self.fs.put(f, filename=os.path.basename(bild_pfad),
                              metadata={"album": album})
        f.close()
        return file_id

    def alben_auflisten(self):
        return sorted(self.db["fs.files"].distinct("metadata.album"))

    def fotos_im_album(self, album):
        namen = []
        for bild in self.fs.find({"metadata.album": album}):
            namen.append(bild.filename)
        return namen

    def album_herunterladen(self, album):
        ziel_ordner = os.path.join(DOWNLOAD_ORDNER, album)
        if not os.path.exists(ziel_ordner):
            os.makedirs(ziel_ordner)

        gespeichert = []
        for bild in self.fs.find({"metadata.album": album}):
            ziel = os.path.join(ziel_ordner, bild.filename)
            f = open(ziel, "wb")
            f.write(bild.read())
            f.close()
            gespeichert.append(ziel)
        return gespeichert

def test_bild_machen(pfad, farbe):
    from PIL import Image
    Image.new("RGB", (64, 64), farbe).save(pfad)

def main():
    db = get_client()["photo_album"]
    album = Fotoalbum(db)

    ordner = os.path.join(os.path.dirname(__file__), "_sample_photos")
    if not os.path.exists(ordner):
        os.makedirs(ordner)
    rot = os.path.join(ordner, "rot.png")
    blau = os.path.join(ordner, "blau.png")
    test_bild_machen(rot, (220, 30, 30))
    test_bild_machen(blau, (30, 30, 220))

    print("Füge Fotos hinzu ...")
    album.foto_hinzufügen("Ferien", rot)
    album.foto_hinzufügen("Ferien", blau)
    album.foto_hinzufügen("Familie", rot)

    print("Alben:", album.alben_auflisten())
    print("Fotos in 'Ferien':", album.fotos_im_album("Ferien"))

    print("\nLade Album 'Ferien' herunter ...")
    for p in album.album_herunterladen("Ferien"):
        print("  ->", p)

main()
