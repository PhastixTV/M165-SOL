# Verbindung zur MongoDB.
# Der Connection-String steht aus Sicherheitsgründen nicht direkt im Code,
# sondern in einer Umgebungsvariable. Wenn keine gesetzt ist,
# nehmen wir die lokale MongoDB.

import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

STANDARD = "mongodb://localhost:27017"

RESTAURANT_DB = "db_restaurants"

def get_connection_string():
    return os.environ.get("MONGO_CONNECTION_STRING", STANDARD)

def get_client():
    return MongoClient(get_connection_string())

def get_db(name):
    return get_client()[name]

if __name__ == "__main__":
    client = get_client()
    print("Verbunden mit:", get_connection_string())
    print("Datenbanken:", client.list_database_names())
