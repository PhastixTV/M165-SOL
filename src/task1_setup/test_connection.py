# Aufgabe 1.2 - kleines Testprogramm für die Verbindung zur MongoDB.
# Es verbindet sich, macht einen Ping und gibt die Datenbanken aus.

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client, get_connection_string

def main():
    print("Verbinde mit MongoDB ...")
    print("Connection-String:", get_connection_string())

    client = get_client()

    client.admin.command("ping")
    print("\nVerbindung hat geklappt!")

    info = client.server_info()
    print("MongoDB Version:", info["version"])

    print("\nVorhandene Datenbanken:")
    for name in client.list_database_names():
        print(" -", name)

main()
