# Aufgabe 6.2 - Demo für die Witze-Datenbank und das Dao_joke.
# Zeigt insert, get_category und delete.

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_connection_string
from dao_joke import Dao_joke
from joke import Joke

def main():
    dao = Dao_joke(get_connection_string())

    id1 = dao.insert(Joke("Why do programmers prefer dark mode? Because light attracts bugs.",
                          ["programming", "pun"], "Ada"))
    id2 = dao.insert(Joke("I told a chemistry joke. There was no reaction.",
                          ["science", "pun"], "Marie"))
    id3 = dao.insert(Joke("There are 10 types of people: those who understand binary and those who don't.",
                          ["programming"], "Alan"))
    print("Insert : 3 Witze angelegt")

    print('\nWitze der Kategorie "programming":')
    for witz in dao.get_category("programming"):
        print("  -", witz)

    print('\nWitze der Kategorie "pun":')
    for witz in dao.get_category("pun"):
        print("  -", witz)

    gelöscht = dao.delete(id2)
    print("\nDelete :", gelöscht, "Witz gelöscht")

    print('\nWitze der Kategorie "pun" nach dem Löschen:')
    for witz in dao.get_category("pun"):
        print("  -", witz)

    dao.delete(id1)
    dao.delete(id3)
    print("\n(Demo-Daten wieder entfernt.)")

main()
