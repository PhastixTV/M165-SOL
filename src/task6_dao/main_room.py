# Aufgabe 6.1 - Demo für das erweiterte Dao_room (create/read/update/delete).

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_connection_string
from dao_room import Dao_room
from room import Room

def main():
    dao = Dao_room(get_connection_string())

    room = Room("Pilatus", 12, True)
    neue_id = dao.create(room)
    print("Create :", dao.col.find_one({"_id": neue_id}))

    geladen = Room(**dao.col.find_one({"_id": neue_id}))
    print("Read   :", geladen)

    geladen.seats = 20
    geladen.is_reservable = False
    geändert = dao.update(geladen)
    print("Update :", geändert, "geändert ->", dao.col.find_one({"_id": neue_id}))

    gelöscht = dao.delete(neue_id)
    print("Delete :", gelöscht, "gelöscht ->", dao.col.find_one({"_id": neue_id}))

main()
