# DAO für die Songs. Wird vom Management und vom Player benutzt.
# Hier ist auch die Suche drin:
#   - Gross-/Kleinschreibung egal
#   - Teiltreffer reichen
#   - die Suchfelder können kombiniert werden (UND)

import sys, os, re, random
import gridfs
from bson import ObjectId
from pymongo import MongoClient
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from song import Song

JUKEBOX_DB = "jukebox"
SONG_COL = "songs"

class Dao_song:
    def __init__(self, connection_string):
        db = MongoClient(connection_string)[JUKEBOX_DB]
        self.col = db[SONG_COL]
        self.fs = gridfs.GridFS(db)

    def insert(self, song):
        return self.col.insert_one(song.to_dict()).inserted_id

    def update(self, song):
        if not hasattr(song, "_id"):
            raise ValueError("Song hat keine _id.")
        daten = {}
        for key in song.to_dict():
            if key != "_id":
                daten[key] = song.to_dict()[key]
        return self.col.update_one({"_id": song._id}, {"$set": daten}).modified_count

    def delete(self, song_id):
        song_id = self.zu_object_id(song_id)
        song = self.col.find_one({"_id": song_id})
        if song and song.get("audio_file_id"):
            try:
                self.fs.delete(song["audio_file_id"])
            except Exception:
                pass
        return self.col.delete_one({"_id": song_id}).deleted_count

    def search(self, name="", artist="", album="", genre=""):
        abfrage = {}
        felder = [("name", name), ("artist", artist), ("album", album), ("genre", genre)]
        for feld, wert in felder:
            if wert and wert.strip() != "":
                abfrage[feld] = {"$regex": re.escape(wert.strip()), "$options": "i"}

        treffer = []
        for doc in self.col.find(abfrage):
            treffer.append(Song(**doc))
        return treffer

    def get_random(self):
        alle = list(self.col.find())
        if len(alle) == 0:
            return None
        return Song(**random.choice(alle))

    def store_audio(self, pfad):
        f = open(pfad, "rb")
        file_id = self.fs.put(f, filename=os.path.basename(pfad))
        f.close()
        return file_id

    def extract_audio(self, audio_file_id, ziel_ordner):
        if not audio_file_id:
            return None
        daten = self.fs.get(audio_file_id)
        if not os.path.exists(ziel_ordner):
            os.makedirs(ziel_ordner)
        ziel = os.path.join(ziel_ordner, daten.filename)
        f = open(ziel, "wb")
        f.write(daten.read())
        f.close()
        return ziel

    def zu_object_id(self, wert):
        if isinstance(wert, str) and ObjectId.is_valid(wert):
            return ObjectId(wert)
        return wert
