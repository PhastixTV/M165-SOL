# Aufgabe 6.2.2 - DAO-Klasse für die Witze.
# Methoden:
#   insert        - neuer Witz hinzufügen
#   get_category  - eine Kategorie übergeben, alle Witze dieser Kategorie zurück
#   delete        - die ID übergeben, der Witz wird gelöscht

import sys, os
from bson import ObjectId
from pymongo import MongoClient
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from joke import Joke

JOKE_DB = "jokes_db"
JOKE_COL = "jokes"

class Dao_joke:
    def __init__(self, connection_string):
        self.col = MongoClient(connection_string)[JOKE_DB][JOKE_COL]

    def insert(self, joke):
        ergebnis = self.col.insert_one(joke.to_dict())
        return ergebnis.inserted_id

    def get_category(self, category):
        witze = []
        for doc in self.col.find({"category": category}):
            witze.append(Joke(**doc))
        return witze

    def delete(self, joke_id):
        if isinstance(joke_id, str) and ObjectId.is_valid(joke_id):
            joke_id = ObjectId(joke_id)
        ergebnis = self.col.delete_one({"_id": joke_id})
        return ergebnis.deleted_count
