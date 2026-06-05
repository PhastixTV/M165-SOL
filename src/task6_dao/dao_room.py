# Aufgabe 6.1 - Dao_room aus dem Beispiel um update und delete ergänzen.
# Das DAO (Data Access Object) macht alle Datenbankzugriffe. Das Hauptprogramm
# arbeitet nur mit dem DAO und muss MongoDB nicht direkt kennen.
#
# Aus dem Beispiel: __init__, create, read
# neu dazu: update, delete

import sys, os
from bson import ObjectId
from pymongo import MongoClient
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from room import Room

class Dao_room:
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.col = MongoClient(connection_string)["buildings"]["rooms"]

    def create(self, room):
        ergebnis = self.col.insert_one(room.__dict__)
        return ergebnis.inserted_id

    def read(self):
        doc = self.col.find_one()
        if doc:
            return Room(**doc)
        return None

    def update(self, room):
        if not hasattr(room, "_id"):
            raise ValueError("Room hat keine _id, kann nicht aktualisiert werden.")

        daten = {}
        for key in room.__dict__:
            if key != "_id":
                daten[key] = room.__dict__[key]

        ergebnis = self.col.update_one({"_id": room._id}, {"$set": daten})
        return ergebnis.modified_count

    def delete(self, room_id):
        if isinstance(room_id, str) and ObjectId.is_valid(room_id):
            room_id = ObjectId(room_id)
        ergebnis = self.col.delete_one({"_id": room_id})
        return ergebnis.deleted_count
