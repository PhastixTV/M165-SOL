# Aufgabe 4.2 - den Connection-String aus einer Umgebungsvariable lesen und
# damit eine Verbindung herstellen.
# Der Connection-String darf nicht im Code stehen, weil dort die Zugangsdaten
# drin sind. Darum steht er in der Umgebungsvariable MONGO_CONNECTION_STRING
# (siehe common/db.py und die Datei .env).
#
# Setzen kann man die Variable z.B. so:
#   PowerShell:  $env:MONGO_CONNECTION_STRING = "mongodb+srv://user:pass@cluster.mongodb.net/"
#
# Das Programm funktioniert mit der lokalen MongoDB genauso wie mit Atlas (Cloud),
# je nachdem was in der Variable steht.

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client, get_connection_string

def passwort_verstecken(text):
    if "@" in text and "//" in text:
        anfang, rest = text.split("//", 1)
        zugang, host = rest.split("@", 1)
        if ":" in zugang:
            user = zugang.split(":", 1)[0]
            return anfang + "//" + user + ":****@" + host
    return text

def main():
    if "MONGO_CONNECTION_STRING" not in os.environ:
        print("Hinweis: die Variable MONGO_CONNECTION_STRING ist nicht gesetzt,")
        print("         es wird der lokale Standard verwendet.\n")

    print("Verwendeter Connection-String:", passwort_verstecken(get_connection_string()), "\n")

    client = get_client()
    client.admin.command("ping")
    print("Verbindung hat geklappt!")
    print("MongoDB Version:", client.server_info()["version"])
    print("Datenbanken:", client.list_database_names())

main()
